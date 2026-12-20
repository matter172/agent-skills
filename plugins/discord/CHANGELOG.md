# Changelog

## [2.0.0](https://github.com/matter172/agent-skills/compare/discord-v1.2.0...discord-v2.0.0) (2026-12-20)


### ⚠ BREAKING CHANGES

* **discord:** a webhook saved with setx or in the user or system environment is no longer used. Add it to the bot vault or the repo .env.

### Features

* **discord:** read the webhook from the bot vault or repo .env ([#65](https://github.com/matter172/agent-skills/issues/65)) ([1a32eac](https://github.com/matter172/agent-skills/commit/1a32eac6d6ef3c89e7547800e353651d9cea71de)), closes [#64](https://github.com/matter172/agent-skills/issues/64)

## [1.2.0](https://github.com/matter172/agent-skills/compare/discord-v1.1.0...discord-v1.2.0) (2026-12-20)


### Features

* **discord:** take github:discord pairs in /discord:setup ([#60](https://github.com/matter172/agent-skills/issues/60)) ([18b6e96](https://github.com/matter172/agent-skills/commit/18b6e969be5a355136da7277d710ae9b735a7d59)), closes [#59](https://github.com/matter172/agent-skills/issues/59)

## [1.1.0](https://github.com/matter172/agent-skills/compare/discord-v1.0.0...discord-v1.1.0) (2026-12-19)


### Features

* **discord:** add /discord:setup ([#37](https://github.com/matter172/agent-skills/issues/37)) ([f58da51](https://github.com/matter172/agent-skills/commit/f58da51da26947e56c8468509bc0514e81578073)), closes [#10](https://github.com/matter172/agent-skills/issues/10)
* **discord:** edit an earlier summary instead of reposting ([#43](https://github.com/matter172/agent-skills/issues/43)) ([d5a6c76](https://github.com/matter172/agent-skills/commit/d5a6c765ae003c84b91ff8524f902475e1520040)), closes [#12](https://github.com/matter172/agent-skills/issues/12)
* **discord:** run /discord:summary as a plugin command ([#39](https://github.com/matter172/agent-skills/issues/39)) ([27bdcca](https://github.com/matter172/agent-skills/commit/27bdccacd4288a1e591e2a4f87a2c85e9b285ca9)), closes [#11](https://github.com/matter172/agent-skills/issues/11)

## 1.0.0 (2026-12-19)


### Bug Fixes

* **discord:** save payloads in the system temp folder ([#21](https://github.com/matter172/agent-skills/issues/21)) ([2d0faa0](https://github.com/matter172/agent-skills/commit/2d0faa02c16110e4870719acb14fe4320c5c3135)), closes [#9](https://github.com/matter172/agent-skills/issues/9)
* **discord:** send one question message per person per link ([#20](https://github.com/matter172/agent-skills/issues/20)) ([80b2e67](https://github.com/matter172/agent-skills/commit/80b2e67ed987c2eacb68d60931170ac47cd2504d)), closes [#8](https://github.com/matter172/agent-skills/issues/8)
