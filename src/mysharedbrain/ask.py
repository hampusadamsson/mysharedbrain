"""Ask the librarian: one interactive agent run per question.

Jobs own the scheduled loop (:mod:`mysharedbrain.jobs`); this module owns the
interactive one. Same shape — the run's tools, servers, step budget and
instructions note come from the ``ask:`` config section — but there is no
schedule: one question in, one run, one answer out.

The agent answers from the vault and files capture entries itself (via the
``give_feedback`` tool) when the vault cannot answer, so "no answer" is never
silent: it lands in the capture queue for review, exactly like a job's misses.
"""

from __future__ import annotations

import asyncio
from collections.abc import Awaitable, Sequence
from dataclasses import dataclass
from typing import Any, cast

from pydantic_ai.messages import (
    ModelRequestPart,
    ModelResponsePart,
    ToolCallPart,
    ToolReturnPart,
)
from pydantic_ai.models import Model

from mysharedbrain.agent import run_agent
from mysharedbrain.config import BrainConfigDocument
from mysharedbrain.service import Librarian

#: Built-in tools whose call args name the note they touch.
_NOTE_ARG_TOOLS = frozenset(
    {
        "read_note",
        "create_note",
        "update_note",
        "append_note",
        "patch_note",
        "delete_note",
        "move_note",
    }
)


class AskTimeout(RuntimeError):
    """The run did not finish inside ``ask.timeout_seconds``."""


async def run_with_timeout[T](
    seconds: float, awaitable: Awaitable[T], *, what: str
) -> T:
    """Await ``awaitable`` but give up after ``seconds``.

    Kept separate from the run so the cap is exercised by a test that does not
    have to sit through a real model call.
    """
    try:
        async with asyncio.timeout(seconds):
            return await awaitable
    except TimeoutError as exc:
        raise AskTimeout(f"{what} did not finish within {seconds:g}s") from exc


@dataclass(frozen=True)
class AskAnswer:
    """What one question produced: the agent's answer plus its evidence."""

    found: bool
    question: str
    note_ids: list[str]
    hits: list[Any]
    entry_id: str
    message: str


def evidence(
    parts: Sequence[ModelRequestPart | ModelResponsePart],
) -> tuple[list[str], str]:
    """Note ids the run touched, and the capture entry it filed (if any).

    ``read_*``/write call args name their notes in order; ``search_notes``
    returns name them. A ``give_feedback`` return carries the queue entry id —
    the run's way of saying the vault could not answer.
    """
    note_ids: list[str] = []
    entry_id = ""
    # The return that settled each call, so a call's args are read only when
    # that call actually succeeded (see the guard on the returns below).
    succeeded = {
        part.tool_call_id
        for part in parts
        if isinstance(part, ToolReturnPart) and part.outcome == "success"
    }
    for part in parts:
        if isinstance(part, ToolCallPart):
            # The same rule as the returns, correlated the other way round: a
            # retried/failed call's args name the note the tool refused, so
            # reading them as evidence would report a note id that does not
            # exist — a link the frontend renders and that 404s.
            if part.tool_call_id not in succeeded:
                continue
            if part.tool_name in _NOTE_ARG_TOOLS and isinstance(part.args, dict):
                for key in ("note_id", "new_id"):
                    value = part.args.get(key)
                    if isinstance(value, str) and value and value not in note_ids:
                        note_ids.append(value)
        elif isinstance(part, ToolReturnPart) and part.outcome == "success":
            # A retried/failed return carries the tool's complaint, not its
            # result: reading it as evidence would report a note id or a
            # capture entry that does not exist.
            if part.tool_name == "search_notes" and isinstance(part.content, list):
                content = cast("list[object]", part.content)
                for value in content:
                    if isinstance(value, str) and value and value not in note_ids:
                        note_ids.append(value)
            elif part.tool_name == "give_feedback" and isinstance(part.content, str):
                entry_id = part.content
    return note_ids, entry_id


def ask_prompt(cfg: BrainConfigDocument, lib: Librarian, question: str) -> str:
    """The user prompt for one question: the ask note (if any) + the question."""
    chunks: list[str] = []
    if cfg.ask.instructions_file:
        try:
            chunks.append(lib.read_note(cfg.ask.instructions_file).content.strip())
        except Exception:
            chunks.append(
                f"(instructions note {cfg.ask.instructions_file!r} not found)"
            )
    chunks.append(f"Question: {question.strip()}")
    chunks.append(
        "Answer from the vault using your tools. If the vault cannot answer, "
        "file the question with give_feedback (kind 'question') so it lands in "
        "the capture queue, and say so in your reply."
    )
    return "\n\n".join(c for c in chunks if c)


async def run_ask(
    cfg: BrainConfigDocument,
    lib: Librarian,
    question: str,
    model: Model | None = None,
) -> AskAnswer:
    """Run one interactive librarian run for ``question``.

    ``model`` overrides the configured model — tests pass a ``TestModel`` so a
    full run can be exercised without credentials. Raises ``ValueError`` on an
    empty question or when ``ask.enabled`` is off.
    """
    clean = question.strip()
    if not clean:
        raise ValueError("question must not be empty")
    if not cfg.ask.enabled:
        raise ValueError("ask the librarian is disabled in the config")
    outcome = await run_with_timeout(
        cfg.ask.timeout_seconds,
        run_agent(cfg, lib, ask_prompt(cfg, lib, clean), cfg.ask, model),
        what="the librarian",
    )
    parts: list[ModelRequestPart | ModelResponsePart] = [
        part for message in outcome.messages for part in message.parts
    ]
    note_ids, entry_id = evidence(parts)
    return AskAnswer(
        found=not entry_id,
        question=clean,
        note_ids=note_ids,
        hits=[],
        entry_id=entry_id,
        message=outcome.output.strip(),
    )


__all__ = [
    "AskAnswer",
    "AskTimeout",
    "ask_prompt",
    "evidence",
    "run_ask",
    "run_with_timeout",
]
