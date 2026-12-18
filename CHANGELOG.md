# Changelog

## [0.3.1](https://github.com/hampusadamsson/mysharedbrain/compare/v0.3.0...v0.3.1) (2026-12-18)


### Bug Fixes

* **frontend:** patch cross-spawn and ws advisories ([#60](https://github.com/hampusadamsson/mysharedbrain/issues/60)) ([1566ca2](https://github.com/hampusadamsson/mysharedbrain/commit/1566ca2b3fcef7cfe90574963fd5980dcfd7e59c))

## [0.3.0](https://github.com/hampusadamsson/mysharedbrain/compare/v0.2.0...v0.3.0) (2026-11-30)


### Features

* **ui:** compose single-child folder chains in sidebar ([f79478b](https://github.com/hampusadamsson/mysharedbrain/commit/f79478b4d960509e8432b3e7c39b9b16c5eb8ac4))


### Bug Fixes

* **ci:** prettier format, bandit B104/B324 ([dbf091e](https://github.com/hampusadamsson/mysharedbrain/commit/dbf091eb95ccd8aa365b832a2edb34afea72bbb1))
* **deps:** patch audited python and frontend vulnerabilities ([#46](https://github.com/hampusadamsson/mysharedbrain/issues/46)) ([4ace9d9](https://github.com/hampusadamsson/mysharedbrain/commit/4ace9d900ff46047b62d99b7ac6d3d60e04bedf9))
* **vault:** exclude dot-directories from listings ([2a93a6c](https://github.com/hampusadamsson/mysharedbrain/commit/2a93a6c7e4816bd5dfba2cd039c4b0bf0705ce7b))

## [0.2.0](https://github.com/hampusadamsson/mysharedbrain/compare/v0.1.0...v0.2.0) (2026-09-26)


### Features

* **ci:** release-please, conventional-commit vetting and versioned images ([7cab708](https://github.com/hampusadamsson/mysharedbrain/commit/7cab708dc57dc813fce905762e4e78037630abd1))
* **import:** a progress modal, and 250 files per import ([bbab246](https://github.com/hampusadamsson/mysharedbrain/commit/bbab2463ee791fe29ae7d428f0d34c158f1ab836))
* **import:** make replacement a choice, and report what an import did ([2530c2c](https://github.com/hampusadamsson/mysharedbrain/commit/2530c2c1eba5136039416c534219bf701d62960d))
* **instructions:** updated instructions to use + upload ([c1ec080](https://github.com/hampusadamsson/mysharedbrain/commit/c1ec0801eab953b87bba7a110aef2e7d044be3f4))
* **pages:** the Pages view browses the vault root ([37009f2](https://github.com/hampusadamsson/mysharedbrain/commit/37009f20f87f43f5c8990a3e092be3c3046859b6))
* **properties:** one key per row, and one row per array entry ([9b88481](https://github.com/hampusadamsson/mysharedbrain/commit/9b884817e09d32ba0bf299b2fe8aa91606e6d9d4))
* **settings:** edit inline instructions in the UI ([127aa4e](https://github.com/hampusadamsson/mysharedbrain/commit/127aa4e03767cbcdcf21668d4505056a13606278))


### Bug Fixes

* **ci:** clear the bot-PR run queue and stop runs piling up ([0a6c0fc](https://github.com/hampusadamsson/mysharedbrain/commit/0a6c0fc1510b145246b968d1a2fbb4ceaad2fe5b))
* **ci:** ignore DL3066 for the image user, with the migration recorded ([a57c6df](https://github.com/hampusadamsson/mysharedbrain/commit/a57c6df64bccbc2b1da0af9b2858b89b5a1b80a8))
* **ci:** install uv before the bandit job uses uvx ([d683186](https://github.com/hampusadamsson/mysharedbrain/commit/d683186dc3f557685263553129a40ae8330f52ad))
* **ci:** issues with linting ([f57029a](https://github.com/hampusadamsson/mysharedbrain/commit/f57029a97a684003d90cac9de8897159f174f4f6))
* **ci:** retry the bot-run approval instead of racing release-please ([e95c575](https://github.com/hampusadamsson/mysharedbrain/commit/e95c5754ebe6130bca1c5c3479f810a52f5122db))
* **ci:** satisfy the lint checks that ran for the first time ([bc05e37](https://github.com/hampusadamsson/mysharedbrain/commit/bc05e371b9899cb23decbb710e2887d68bb0aa4e))
* **ci:** unbound variable in the release-image log line ([9daf140](https://github.com/hampusadamsson/mysharedbrain/commit/9daf1404849f6e5d1fff13dbb10eb9545f704e1c))
* **config:** prune per value inside dict-typed settings ([a66f4c9](https://github.com/hampusadamsson/mysharedbrain/commit/a66f4c94d357c1e27d84a284c1e93386e7819ed2))
* **config:** tolerate schema drift in saved settings ([bd0ca7f](https://github.com/hampusadamsson/mysharedbrain/commit/bd0ca7fdad396e49cf512ec26d15f6a57e7e3422))
* **upload:** offer import on an empty vault, and test the import path ([c308d91](https://github.com/hampusadamsson/mysharedbrain/commit/c308d91c4c340cd967256815359138839f5c4431))


### Documentation

* put the badger under the badges ([bd9ab74](https://github.com/hampusadamsson/mysharedbrain/commit/bd9ab746cfa4931f1fe7bf4142e9624db4e07743))
* restructure the README around what it is, quick start and how to operate ([822cc8d](https://github.com/hampusadamsson/mysharedbrain/commit/822cc8dc89dc93cdb66eb4a0461d4ecc6f71f42a))
* slim the README around what it is and the problem it solves ([78fc1a4](https://github.com/hampusadamsson/mysharedbrain/commit/78fc1a437010f08ce685ecaa9200f266a7eab3ed))
* the problem is context, and the API section becomes a REST/MCP table ([a21b195](https://github.com/hampusadamsson/mysharedbrain/commit/a21b19590e51dca4167ee81c0bb93521fc64a555))
* workflow badges and a job-batch table in the README ([69d3954](https://github.com/hampusadamsson/mysharedbrain/commit/69d39547de66a58b390df49749f7853e54713c98))
