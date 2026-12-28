# The-Vibe-Company/quivr 深度分析

> 阅读档位：选型尽调（profile=adoption_due_diligence）
> 注意力预算：定位 15 / 架构 15 / 抽象 10 / ADR 10 / 扩展 5 / 经验卡 0 / 工程维护 45
> 证据约定：[事实] 确定性提取 · [判断] 有 file:line 或文档锚点 · [未获得] 当前未采集

## 导读

> **是什么**：An open-source engine that turns continuous content streams into search and monitoring. Durable ingestion, hybrid search, alerts, and plugins for formats, models and business rules.
> **架构一句话**：[判断] 顶层以 `internal`、`docs-site`、`docs` 为主，入口为 `cmd/quivr-autoscaler/main.go`（静态结构判断，未做动态跟踪）。
> **最大风险**：Top1 贡献者占比 71.78%，决策集中度需关注
> **不适合**：需要稳定 API/长期支持承诺的场景，请先核对发布节奏与维护状态；依赖链许可证与权重许可能力当前未采集，不能据此做出商用结论。

## 1. 项目定位与目标

[事实] The-Vibe-Company/quivr 属于 `frontend` 领域、`classic` 通道，主语言 Go（59%），39,725 stars / 3,716 forks。

[事实] 项目自述：An open-source engine that turns continuous content streams into search and monitoring. Durable ingestion, hybrid search, alerts, and plugins for formats, models and business rules.。

[事实] README 摘要：`quivr-plugin-sdk` (import `quivr_plugin`) implements the Plugin Protocol v0 (contract) for all five Contributions: normalizers, alert rules, connectors, ingestion and retrieval. It has no Temporal, Weaviate or database clients, and its runtime dependencies are PyYAML, jsonschema (MIT) and the OpenTelemetry API (Apache 2.0). Python 3.12 or later. The SDK is installed from this repository; it is not published to PyPI in v0.。

- **目标用户**：[判断] 模型工程师 / 推理基础设施开发者；应用与平台开发者
- **替代方案与差异**：[未获得] 本次未采集竞品对比与 roadmap，不得据此推断「没有替代品」。
- **不解决什么**：[未获得] 没有路线图与 issue 语料，无法可靠界定能力边界。

[判断] 阶段信号：仓库已存在 1,326 天，近一年发布 74 个版本，最近提交距今 16 天，维护状态「active」。这只说明是否仍在维护，不等于成熟度结论。

## 2. 架构全景

### 2.1 上下文边界

[判断] 架构说明文档：`.agents/skills/humanizer/README.md`, `.agents/skills/mermaid-diagrams/README.md`, `conformance/README.md`, `contracts/http/v0/README.md`, `contracts/plugins/v0/README.md`；边界结论来自文档与目录结构，未经运行验证。
[事实] 硬件/内核线索：vendors=[nvidia]、kernel_langs=[cuda]。

### 2.2 模块职责

| 模块 | 文件数 | 职责（启发式） |
|---|---:|---|
| `internal` | 1,201 | 业务实现（职责需人工确认） |
| `docs-site` | 168 | 文档 |
| `docs` | 219 | 文档 |
| `quivr-search` | 332 | 业务实现（职责需人工确认） |
| `plugins` | 400 | 业务实现（职责需人工确认） |

### 2.3 一次调用的路径（运行时视图）

[判断] 静态推断：`cmd/quivr-autoscaler/main.go`, `cmd/quivr-plugin-api/main.go`, `cmd/quivr-reference/main.go`, `cmd/quivr/main.go`, `deploy/plugins/cmd/quivr-plugins-api/main.go`, `deploy/plugins/cmd/quivr-plugins-worker/main.go`, `deploy/plugins/cmd/quivr-plugins/main.go`, `internal/plugins/scaffold/templates/connector/__PLUGIN_MODULE__/__main__.py`, `internal/plugins/scaffold/templates/normalizer/__PLUGIN_MODULE__/__main__.py`, `internal/plugins/scaffold/templates/push/__PLUGIN_MODULE__/__main__.py`, `internal/plugins/scaffold/templates/subscription/__PLUGIN_MODULE__/__main__.py`, `plugins/alerts/alerts/__main__.py`, `plugins/audio-transcribe/main.go`, `plugins/core-ingest/main.go`, `plugins/core-retrieve/main.go`, `plugins/crossmodal-image/main.go`, `plugins/http-rerank/main.go`, `plugins/image-metadata/main.go`, `plugins/jev-rerank/jev_rerank/__main__.py`, `plugins/m365-mail/main.go`, `plugins/multimodal-embed/main.go`, `plugins/newsml-g2/newsml_g2/__main__.py`, `plugins/newsroom-retrieve/main.go`, `plugins/object-storage-archive/main.go`, `plugins/object-storage-prefix/main.go`, `plugins/pdf-text/pdf_text/__main__.py`, `plugins/push-source/push_source/__main__.py`, `plugins/rss/main.go`, `plugins/x-list/main.go`, `quivr-search/agent/index.ts`, `sdks/go/examples/fusion-retriever/main.go`, `sdks/go/examples/hash-embedder/main.go`, `sdks/go/examples/static-source/main.go`, `sdks/go/quivrplugin/testdata/conformance/main.go`, `sdks/python/examples/static-source/static_source/__main__.py`, `tests/fakeplugin/main.go`, `tests/fakes/cmd/embedding/main.go`, `tests/fakes/cmd/graph/main.go`, `tests/fakes/cmd/otlp/main.go`, `tests/fakes/cmd/x/main.go`, `tests/fakes/load-plugin/main.go`, `tests/load/hydration-after-restart/main.go`, `tests/load/parallel-journal-acceptance/main.go`, `tests/load/routing-switch-under-import/main.go` → 输出。内部 import 边约 0 条，只用于判断调用方向；**未做运行时跟踪**，参数与分支需读源码确认。

### 2.4 数据与控制流

[未获得] 未检测到并行/缓存轴证据；不代表项目中不存在。

```mermaid
graph TD
  A[无可提取的内部模块依赖边]
```

## 3. 核心抽象与契约

[未获得] 本次源码切片未识别到显式接口/注册模式；这不等于项目没有抽象层，只说明当前采集粒度不足。

入口候选（可作为契约阅读起点）：`cmd/quivr-autoscaler/main.go`、`cmd/quivr-plugin-api/main.go`、`cmd/quivr-reference/main.go`、`cmd/quivr/main.go`、`deploy/plugins/cmd/quivr-plugins-api/main.go`、`deploy/plugins/cmd/quivr-plugins-worker/main.go`、`deploy/plugins/cmd/quivr-plugins/main.go`、`internal/plugins/scaffold/templates/connector/__PLUGIN_MODULE__/__main__.py`、`internal/plugins/scaffold/templates/normalizer/__PLUGIN_MODULE__/__main__.py`、`internal/plugins/scaffold/templates/push/__PLUGIN_MODULE__/__main__.py`、`internal/plugins/scaffold/templates/subscription/__PLUGIN_MODULE__/__main__.py`、`plugins/alerts/alerts/__main__.py`、`plugins/audio-transcribe/main.go`、`plugins/core-ingest/main.go`、`plugins/core-retrieve/main.go`、`plugins/crossmodal-image/main.go`、`plugins/http-rerank/main.go`、`plugins/image-metadata/main.go`、`plugins/jev-rerank/jev_rerank/__main__.py`、`plugins/m365-mail/main.go`、`plugins/multimodal-embed/main.go`、`plugins/newsml-g2/newsml_g2/__main__.py`、`plugins/newsroom-retrieve/main.go`、`plugins/object-storage-archive/main.go`、`plugins/object-storage-prefix/main.go`、`plugins/pdf-text/pdf_text/__main__.py`、`plugins/push-source/push_source/__main__.py`、`plugins/rss/main.go`、`plugins/x-list/main.go`、`quivr-search/agent/index.ts`、`sdks/go/examples/fusion-retriever/main.go`、`sdks/go/examples/hash-embedder/main.go`、`sdks/go/examples/static-source/main.go`、`sdks/go/quivrplugin/testdata/conformance/main.go`、`sdks/python/examples/static-source/static_source/__main__.py`、`tests/fakeplugin/main.go`、`tests/fakes/cmd/embedding/main.go`、`tests/fakes/cmd/graph/main.go`、`tests/fakes/cmd/otlp/main.go`、`tests/fakes/cmd/x/main.go`、`tests/fakes/load-plugin/main.go`、`tests/load/hydration-after-restart/main.go`、`tests/load/parallel-journal-acceptance/main.go`、`tests/load/routing-switch-under-import/main.go`

## 4. 关键设计决策（ADR）

每条固定六字段：决策 / 替代 / 代价 / 证据 / 可复用规则 / 边界·反模式。

### ADR-1 · t1: SDK 模型由契约 schema 生成，禁止手改

- **决策**：SDK 模型由契约 schema 生成，禁止手改
- **替代**：手写并维护模型类
- **代价**：契约变更需重跑生成器并同步两套 SDK
- **证据**：`sdks/python/README.md:118`
- **可复用规则**：跨语言契约用生成代码保证一致，禁止手改产物
- **边界/反模式**：契约频繁试验期或仅单一语言消费时不值得引入生成链

### ADR-2 · t2: SDK 不依赖 Temporal/Weaviate/数据库客户端

- **决策**：SDK 不依赖 Temporal/Weaviate/数据库客户端
- **替代**：SDK 内置引擎依赖
- **代价**：插件作者需自行接入外部系统
- **证据**：`sdks/python/README.md:6`
- **可复用规则**：插件 SDK 只依赖协议与校验库，保持轻量可嵌入
- **边界/反模式**：需要 SDK 直接提供存储或编排能力时该边界不成立

### ADR-3 · t3: 错误分 Retryable/Terminal 映射 503/422

- **决策**：错误分 Retryable/Terminal 映射 503/422
- **替代**：统一 500 内部错误
- **代价**：插件作者必须正确分类失败语义
- **证据**：`sdks/python/README.md:78`
- **可复用规则**：协议层显式区分可重试与终态错误，便于引擎重放
- **边界/反模式**：无重试语义的一次性批处理场景收益有限

### ADR-4 · t4: SDK 校验响应 schema 与 max_response_bytes

- **决策**：SDK 校验响应 schema 与 max_response_bytes
- **替代**：完全交由引擎侧校验
- **代价**：插件进程多一次序列化与校验开销
- **证据**：`sdks/python/README.md:79`
- **可复用规则**：在生产者侧做契约校验，把错误提前到插件进程
- **边界/反模式**：超大响应或高吞吐路径可关闭校验换取延迟

### ADR-5 · t5: 输入 Blob 读取校验 size 与 sha256 并拒绝重定向

- **决策**：输入 Blob 读取校验 size 与 sha256 并拒绝重定向
- **替代**：直接信任远端 URL 内容
- **代价**：需额外哈希计算与连接池管理
- **证据**：`sdks/python/README.md:80`
- **可复用规则**：外部输入先校验完整性与大小，再进入业务逻辑
- **边界/反模式**：可信内网静态资源可放宽校验以省开销

### ADR-6 · t6: 决策必须只依赖记录、表达式与配置

- **决策**：决策必须只依赖记录、表达式与配置
- **替代**：依赖调用顺序或外部可变状态
- **代价**：插件无法利用跨调用缓存做决策
- **证据**：`sdks/python/README.md:47`
- **可复用规则**：核心可自由批处理与重放，插件决策须无副作用
- **边界/反模式**：有状态流式聚合类插件不适用该约束

## 5. 扩展与改造路径

[未获得] 未识别到显式插件/注册点。

[判断] 新增能力的静态路径（需按实际代码复核）：

1. 在入口处接入参数/配置（入口候选：`cmd/quivr-autoscaler/main.go`, `cmd/quivr-plugin-api/main.go`, `cmd/quivr-reference/main.go`, `cmd/quivr/main.go`, `deploy/plugins/cmd/quivr-plugins-api/main.go`, `deploy/plugins/cmd/quivr-plugins-worker/main.go`, `deploy/plugins/cmd/quivr-plugins/main.go`, `internal/plugins/scaffold/templates/connector/__PLUGIN_MODULE__/__main__.py`, `internal/plugins/scaffold/templates/normalizer/__PLUGIN_MODULE__/__main__.py`, `internal/plugins/scaffold/templates/push/__PLUGIN_MODULE__/__main__.py`, `internal/plugins/scaffold/templates/subscription/__PLUGIN_MODULE__/__main__.py`, `plugins/alerts/alerts/__main__.py`, `plugins/audio-transcribe/main.go`, `plugins/core-ingest/main.go`, `plugins/core-retrieve/main.go`, `plugins/crossmodal-image/main.go`, `plugins/http-rerank/main.go`, `plugins/image-metadata/main.go`, `plugins/jev-rerank/jev_rerank/__main__.py`, `plugins/m365-mail/main.go`, `plugins/multimodal-embed/main.go`, `plugins/newsml-g2/newsml_g2/__main__.py`, `plugins/newsroom-retrieve/main.go`, `plugins/object-storage-archive/main.go`, `plugins/object-storage-prefix/main.go`, `plugins/pdf-text/pdf_text/__main__.py`, `plugins/push-source/push_source/__main__.py`, `plugins/rss/main.go`, `plugins/x-list/main.go`, `quivr-search/agent/index.ts`, `sdks/go/examples/fusion-retriever/main.go`, `sdks/go/examples/hash-embedder/main.go`, `sdks/go/examples/static-source/main.go`, `sdks/go/quivrplugin/testdata/conformance/main.go`, `sdks/python/examples/static-source/static_source/__main__.py`, `tests/fakeplugin/main.go`, `tests/fakes/cmd/embedding/main.go`, `tests/fakes/cmd/graph/main.go`, `tests/fakes/cmd/otlp/main.go`, `tests/fakes/cmd/x/main.go`, `tests/fakes/load-plugin/main.go`, `tests/load/hydration-after-restart/main.go`, `tests/load/parallel-journal-acceptance/main.go`, `tests/load/routing-switch-under-import/main.go`）；
2. 复用上表中的注册/分派结构，实现新的后端或适配器；
3. 补对应测试与文档，再走发布流程。

- 扩展文档：`contracts/plugins/v0/README.md`
- 改造成本：[未获得] 需要先确认契约稳定性与测试覆盖，本报告不估算人日。

## 6. 经验卡

### 经验 1 · 跨语言契约用生成代码保证一致，禁止手改产物

- **证据**：`sdks/python/README.md:118`（来自 The-Vibe-Company/quivr）
- **适用边界**：契约频繁试验期或仅单一语言消费时不值得引入生成链
- **反模式**：在边界之外照搬「SDK 模型由契约 schema 生成，禁止手改」，代价会变成「契约变更需重跑生成器并同步两套 SDK」
- **如果我来做**：先确认边界成立，再选择「SDK 模型由契约 schema 生成，禁止手改」而非「手写并维护模型类」

### 经验 2 · 插件 SDK 只依赖协议与校验库，保持轻量可嵌入

- **证据**：`sdks/python/README.md:6`（来自 The-Vibe-Company/quivr）
- **适用边界**：需要 SDK 直接提供存储或编排能力时该边界不成立
- **反模式**：在边界之外照搬「SDK 不依赖 Temporal/Weaviate/数据库客户端」，代价会变成「插件作者需自行接入外部系统」
- **如果我来做**：先确认边界成立，再选择「SDK 不依赖 Temporal/Weaviate/数据库客户端」而非「SDK 内置引擎依赖」

### 经验 3 · 协议层显式区分可重试与终态错误，便于引擎重放

- **证据**：`sdks/python/README.md:78`（来自 The-Vibe-Company/quivr）
- **适用边界**：无重试语义的一次性批处理场景收益有限
- **反模式**：在边界之外照搬「错误分 Retryable/Terminal 映射 503/422」，代价会变成「插件作者必须正确分类失败语义」
- **如果我来做**：先确认边界成立，再选择「错误分 Retryable/Terminal 映射 503/422」而非「统一 500 内部错误」

### 经验 4 · 在生产者侧做契约校验，把错误提前到插件进程

- **证据**：`sdks/python/README.md:79`（来自 The-Vibe-Company/quivr）
- **适用边界**：超大响应或高吞吐路径可关闭校验换取延迟
- **反模式**：在边界之外照搬「SDK 校验响应 schema 与 max_response_bytes」，代价会变成「插件进程多一次序列化与校验开销」
- **如果我来做**：先确认边界成立，再选择「SDK 校验响应 schema 与 max_response_bytes」而非「完全交由引擎侧校验」

### 经验 5 · 外部输入先校验完整性与大小，再进入业务逻辑

- **证据**：`sdks/python/README.md:80`（来自 The-Vibe-Company/quivr）
- **适用边界**：可信内网静态资源可放宽校验以省开销
- **反模式**：在边界之外照搬「输入 Blob 读取校验 size 与 sha256 并拒绝重定向」，代价会变成「需额外哈希计算与连接池管理」
- **如果我来做**：先确认边界成立，再选择「输入 Blob 读取校验 size 与 sha256 并拒绝重定向」而非「直接信任远端 URL 内容」

## 附录 A 证据索引与未知项

### A1. 代码证据索引

| id | 决策 | 证据 |
|---|---|---|
| t1 | SDK 模型由契约 schema 生成，禁止手改 | `sdks/python/README.md:118` |
| t2 | SDK 不依赖 Temporal/Weaviate/数据库客户端 | `sdks/python/README.md:6` |
| t3 | 错误分 Retryable/Terminal 映射 503/422 | `sdks/python/README.md:78` |
| t4 | SDK 校验响应 schema 与 max_response_bytes | `sdks/python/README.md:79` |
| t5 | 输入 Blob 读取校验 size 与 sha256 并拒绝重定向 | `sdks/python/README.md:80` |
| t6 | 决策必须只依赖记录、表达式与配置 | `sdks/python/README.md:47` |
| t7 | SDK 仅从仓库安装，v0 不发布 PyPI | `sdks/python/README.md:10` |
| t8 | HTTP 适配器延续 W3C trace context | `sdks/python/README.md:24` |

- 置信度：med
- 架构范式标签：广适配、模块化

### A2. 外部资料

- 来源：deepwiki
- url：https://deepwiki.com/The-Vibe-Company/quivr
- fetched_at：2026-12-28T21:26:10Z
- sha256：`651d436ac48be06abc54050b534f9d013f48c377229f75957c95549a80623038`
- 判定：hit — 正文含 11 个仓库内真实路径（阈值 3）
- 原文快照：`source.txt`（与判定元数据分文件存放）

### A3. 未获得项

- 依赖链许可证、模型权重/数据许可、CLA —— 未采集；
- issue/PR 响应质量、CI 运行结果 —— 未采集；
- roadmap、竞品对比、用户画像 —— 未采集；
**未获得的指标**：

- `used_by`：GitHub 无公开 API；L0 标注为未获得，不估算


## 附录 B 许可证 / 维护 / 工程 / 成本

### B1. 许可证与合规风险

[事实] 主许可证 **MIT**；组织类型 —；治理文档：未检出。

[未获得] 依赖链是否存在 GPL/AGPL、模型权重与数据集许可、CLA 要求；这些必须人工或由后续数据源补齐，本报告不给出「可商用」结论。

### B2. 维护状态与风险

[事实] 贡献者 117 人，Top1 占比 71.78%；近 90 天 / 365 天提交 1,244 / 1,338 次；最近提交距今 16 天，维护状态「active」。

- Top1 贡献者占比 71.78%，决策集中度需关注
- 未检出治理文档，贡献与决策流程可能不透明

### B3. 运行与工程体系

[事实] 仓库约 3,886 个文件、46.3 MiB；本次采集 20 个源码切片（tarball `a71e139975d0f639`）。
[事实] 语言构成：CSS 1.13%、Dockerfile 0.15%、Go 58.59%、Go Template 0.10%、HTML 0.00%、JavaScript 6.91%、MDX 2.41%、Makefile 0.03%、PLpgSQL 0.24%、Python 22.92%、Shell 0.38%、TypeScript 7.14%；硬件 vendors=[nvidia]、kernel_langs=[cuda]。

[未获得] 构建脚本、依赖安装、测试体系、CI/CD、配置与 secret 管理未采集；本报告不能回答「能否在目标环境跑起来」。

**特征卡已知限制**：

- 证据来自 20 个源码切片的逐行扫描，未覆盖文件不计入
- issue_close_ratio_90d 需 search API，L0/L1 未调用
- cncf_or_foundation 与 Organization 的 org_type 细分需人工判定，置 null

### B4. 运行元数据与成本

| 项 | 值 |
|---|---|
| 仓库 | The-Vibe-Company/quivr |
| commit | `f3db6062445656c6353f635a9c1cdcd620dc6693` |
| 分析基准时间 (as-of) | 2026-12-28T11:38:28Z |
| 通道 / 领域 | classic / frontend |
| 请求档位 (requested_depth) | fast |
| **实际档位** (actual_depth) | fast |
| 降级原因 (reason) | baseline — 按通道基线 |
| 配额状态 (quota_state) | strong 0/1、fast 0/5（周起点 2026-12-28）；tokens 周 0/2000000、月 203050/6000000（月起点 2026-12-01） |
| 快照 sha256 | `d13dc07694febb319a0b398a696bf946a48bbb00ac92640faf096a1f09f75ca6` |
| 成本说明 | 本次 ¥0.0256（模型调用 1 次）；输入 10,163 tok / 命中 256 tok / 输出 719 tok |
| 累计 | 本周 ¥0.0256 / 10,882 tok；本月 ¥0.4851 / 213,932 tok |
| 单价 | deepseek-flash 输入未命中 ¥2/M · 缓存命中 ¥0.04/M · 输出 ¥8/M（官方中文页，核对 2026-11-03，取高峰价；低谷约为一半） |
| 口径 | 本次分析的成本（不含开发期重复调用）；账户累计见 cost；成本说明同 as-of 重跑不变（幂等优先）；两者不一致是设计，不是 bug |

**档位决策链路**：

1. L1 通道基线：classic → strong；自动链按 auto_default=fast 取更省档位 → fast（非 L4 人工 override）
2. 凭据：齐全
3. L2 周配额：fast 已用 0/5，未用满
4. L3 预算：估算 5181 × 安全系数 1.3 = 6735 tok（单选上限 120000），周 0/2000000
5. 结论：实际档位 fast（按通道基线）

**上下文组装**（裁剪发生在调用之前）：

| 块 | 优先级 | 估算 token |
|---|---|---|
| featcard | 1 | 2,328 |
| readme | 2 | 2,853 |

- 丢弃：—
- 合计 5,181 / 上限 120,000

### B5. 特征卡摘要

- 卡文件：`data/featcards/The-Vibe-Company__quivr__f3db6062445656c6353f635a9c1cdcd620dc6693.json`（schema 1.0）
- 入口文件：cmd/quivr-autoscaler/main.go, cmd/quivr-plugin-api/main.go, cmd/quivr-reference/main.go, cmd/quivr/main.go, deploy/plugins/cmd/quivr-plugins-api/main.go, deploy/plugins/cmd/quivr-plugins-worker/main.go, deploy/plugins/cmd/quivr-plugins/main.go, internal/plugins/scaffold/templates/connector/__PLUGIN_MODULE__/__main__.py, internal/plugins/scaffold/templates/normalizer/__PLUGIN_MODULE__/__main__.py, internal/plugins/scaffold/templates/push/__PLUGIN_MODULE__/__main__.py, internal/plugins/scaffold/templates/subscription/__PLUGIN_MODULE__/__main__.py, plugins/alerts/alerts/__main__.py, plugins/audio-transcribe/main.go, plugins/core-ingest/main.go, plugins/core-retrieve/main.go, plugins/crossmodal-image/main.go, plugins/http-rerank/main.go, plugins/image-metadata/main.go, plugins/jev-rerank/jev_rerank/__main__.py, plugins/m365-mail/main.go, plugins/multimodal-embed/main.go, plugins/newsml-g2/newsml_g2/__main__.py, plugins/newsroom-retrieve/main.go, plugins/object-storage-archive/main.go, plugins/object-storage-prefix/main.go, plugins/pdf-text/pdf_text/__main__.py, plugins/push-source/push_source/__main__.py, plugins/rss/main.go, plugins/x-list/main.go, quivr-search/agent/index.ts, sdks/go/examples/fusion-retriever/main.go, sdks/go/examples/hash-embedder/main.go, sdks/go/examples/static-source/main.go, sdks/go/quivrplugin/testdata/conformance/main.go, sdks/python/examples/static-source/static_source/__main__.py, tests/fakeplugin/main.go, tests/fakes/cmd/embedding/main.go, tests/fakes/cmd/graph/main.go, tests/fakes/cmd/otlp/main.go, tests/fakes/cmd/x/main.go, tests/fakes/load-plugin/main.go, tests/load/hydration-after-restart/main.go, tests/load/parallel-journal-acceptance/main.go, tests/load/routing-switch-under-import/main.go
- 最大目录深度：9；monorepo：是
- 源码切片：20 个文件（tarball `a71e139975d0f639`）
- 依赖：直接 / 传递 = — / —（L1 未解析清单文件）

**并行轴**

- 并行 `CP` = false（无证据）
- 并行 `DP` = false（无证据）
- 并行 `EP` = false（无证据）
- 并行 `PP` = false（无证据）
- 并行 `SP` = false（无证据）
- 并行 `TP` = false（无证据）

**缓存**

- 缓存 `kv_offload` = false（无证据）
- 缓存 `paged` = false（无证据）
- 缓存 `prefix_reuse` = false（无证据）
- 缓存 `radix` = false（无证据）

- 硬件：vendors=[nvidia]、arch_gates=[]、kernel_langs=[cuda]
- 治理文档：否

**依赖图**（内部模块 import 边，节点/边排序后输出）

```mermaid
graph TD
  A[无可提取的内部模块依赖边]
```

**已知限制**：

- 证据来自 20 个源码切片的逐行扫描，未覆盖文件不计入
- issue_close_ratio_90d 需 search API，L0/L1 未调用
- cncf_or_foundation 与 Organization 的 org_type 细分需人工判定，置 null

### B6. 体检事实（确定性，零 LLM）

| 指标 | 值 |
|---|---|
| Star / Fork | 39,725 / 3,716 |
| 被依赖 (Used by) | — |
| 贡献者 / Top1 占比 | 117 / 71.78% |
| Top10 贡献集中度 | 94.10% |
| 90 天 / 365 天提交 | 1,244 / 1,338 |
| 最近提交 / 距今天数 | 2026-12-12T20:49:09Z / 16 |
| 维护状态 | active |
| 项目年龄 / 发布数(365d) | 1,326 天 / 74 |
| 组织类型 / 许可证 | — / MIT |
| 文件数 / 体积 | 3,886 / 46.3 MiB |
| 内部模块依赖边 | 0 |

**语言构成**：CSS 1.13%、Dockerfile 0.15%、Go 58.59%、Go Template 0.10%、HTML 0.00%、JavaScript 6.91%、MDX 2.41%、Makefile 0.03%、PLpgSQL 0.24%、Python 22.92%、Shell 0.38%、TypeScript 7.14%

**模块体量 Top10**

| 模块 | 文件数 | 字节 |
|---|---|---|
| internal | 1,201 | 13,033,140 |
| docs-site | 168 | 9,191,292 |
| docs | 219 | 4,856,309 |
| quivr-search | 332 | 4,270,903 |
| plugins | 400 | 4,041,713 |
| scripts | 284 | 3,867,850 |
| .agents | 248 | 1,515,132 |
| deploy | 93 | 1,419,811 |
| sdks | 165 | 1,311,785 |
| client | 3 | 1,257,292 |

**未获得的指标**：

- `used_by`：GitHub 无公开 API；L0 标注为未获得，不估算
