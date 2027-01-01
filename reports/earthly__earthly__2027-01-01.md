# earthly/earthly 深度分析

> 阅读档位：选型尽调（profile=adoption_due_diligence）
> 注意力预算：定位 15 / 架构 15 / 抽象 10 / ADR 10 / 扩展 5 / 经验卡 0 / 工程维护 45
> 证据约定：[事实] 确定性提取 · [判断] 有 file:line 或文档锚点 · [未获得] 当前未采集

## 导读

> **是什么**：Super simple build framework with fast, repeatable builds and an instantly familiar syntax – like Dockerfile and Makefile had a baby.
> **架构一句话**：[判断] 顶层以 `docs`、`util`、`examples` 为主，入口为 `cmd/debugger/main.go`（静态结构判断，未做动态跟踪）。
> **最大风险**：Top1 贡献者占比 40.56%，决策集中度需关注
> **不适合**：需要稳定 API/长期支持承诺的场景，请先核对发布节奏与维护状态；依赖链许可证与权重许可能力当前未采集，不能据此做出商用结论。

## 1. 项目定位与目标

[事实] earthly/earthly 属于 `未指定` 领域、`classic` 通道，主语言 Go（71%），12,058 stars / 464 forks。

[事实] 项目自述：Super simple build framework with fast, repeatable builds and an instantly familiar syntax – like Dockerfile and Makefile had a baby.。

[事实] README 摘要：We host a rpm repository which fedora and CentOS users can use to install earthly. TODO: move these notes elsewhere, this readme should only be notes on how to release to our repo, and is only intended for those with access to earthly credentials. fedora users can use this guide to set up our repo: First install the following tools: sudo dnf -y install dnf-plugins-core Second, add earthly's repo dnf config-manager \ --add-repo \。

- **目标用户**：[判断] 应用与平台开发者；终端用户与性能调优人员
- **替代方案与差异**：[未获得] 本次未采集竞品对比与 roadmap，不得据此推断「没有替代品」。
- **不解决什么**：[未获得] 没有路线图与 issue 语料，无法可靠界定能力边界。

[判断] 阶段信号：仓库已存在 2,486 天，近一年发布 0 个版本，最近提交距今 70 天，维护状态「active」。这只说明是否仍在维护，不等于成熟度结论。

## 2. 架构全景

### 2.1 上下文边界

[判断] 架构说明文档：`.github/workflows/README.md`, `README.md`, `docs-internals/README.md`, `docs/README.md`, `examples/README.md`；边界结论来自文档与目录结构，未经运行验证。
[事实] 硬件/内核线索：vendors=[]、kernel_langs=[]。

### 2.2 模块职责

| 模块 | 文件数 | 职责（启发式） |
|---|---:|---|
| `docs` | 123 | 文档 |
| `util` | 138 | 业务实现（职责需人工确认） |
| `examples` | 413 | 示例与基准 |
| `img` | 4 | 业务实现（职责需人工确认） |
| `ast` | 86 | 业务实现（职责需人工确认） |

### 2.3 一次调用的路径（运行时视图）

[判断] 静态推断：`cmd/debugger/main.go`, `cmd/earthly/main.go`, `examples/cache-command/npm/index.js`, `examples/cpp/src/main.cpp`, `examples/cutoff-optimization/src/main.cpp`, `examples/go-monorepo/services/one/main.go`, `examples/go-monorepo/services/two/main.go`, `examples/go/main.go`, `examples/js/src/index.js`, `examples/monorepo/js/index.js`, `examples/multiplatform-cross-compile/main.go`, `examples/react/src/index.js`, `examples/readme/go1/main.go`, `examples/readme/go2/main.go`, `examples/readme/proto/main.go`, `examples/rust/src/main.rs`, `examples/tutorial/go/part1/main.go`, `examples/tutorial/go/part2/main.go`, `examples/tutorial/go/part3/main.go`, `examples/tutorial/go/part4/main.go`, `examples/tutorial/go/part5/main.go`, `examples/tutorial/go/part6/main.go`, `examples/tutorial/js/part1/src/index.js`, `examples/tutorial/js/part2/src/index.js`, `examples/tutorial/js/part3/src/index.js`, `examples/tutorial/js/part4/src/index.js`, `examples/tutorial/js/part5/src/index.js`, `examples/tutorial/js/part6/app/src/index.js`, `examples/typescript-node/src/index.ts`, `scripts/unit-test-parser/main.go`, `tests/go-project/main.go`, `tests/remote-cache/test2/src/index.js` → 输出。内部 import 边约 0 条，只用于判断调用方向；**未做运行时跟踪**，参数与分支需读源码确认。

### 2.4 数据与控制流

[未获得] 未检测到并行/缓存轴证据；不代表项目中不存在。

```mermaid
graph TD
  A[无可提取的内部模块依赖边]
```

## 3. 核心抽象与契约

[未获得] 本次源码切片未识别到显式接口/注册模式；这不等于项目没有抽象层，只说明当前采集粒度不足。

入口候选（可作为契约阅读起点）：`cmd/debugger/main.go`、`cmd/earthly/main.go`、`examples/cache-command/npm/index.js`、`examples/cpp/src/main.cpp`、`examples/cutoff-optimization/src/main.cpp`、`examples/go-monorepo/services/one/main.go`、`examples/go-monorepo/services/two/main.go`、`examples/go/main.go`、`examples/js/src/index.js`、`examples/monorepo/js/index.js`、`examples/multiplatform-cross-compile/main.go`、`examples/react/src/index.js`、`examples/readme/go1/main.go`、`examples/readme/go2/main.go`、`examples/readme/proto/main.go`、`examples/rust/src/main.rs`、`examples/tutorial/go/part1/main.go`、`examples/tutorial/go/part2/main.go`、`examples/tutorial/go/part3/main.go`、`examples/tutorial/go/part4/main.go`、`examples/tutorial/go/part5/main.go`、`examples/tutorial/go/part6/main.go`、`examples/tutorial/js/part1/src/index.js`、`examples/tutorial/js/part2/src/index.js`、`examples/tutorial/js/part3/src/index.js`、`examples/tutorial/js/part4/src/index.js`、`examples/tutorial/js/part5/src/index.js`、`examples/tutorial/js/part6/app/src/index.js`、`examples/typescript-node/src/index.ts`、`scripts/unit-test-parser/main.go`、`tests/go-project/main.go`、`tests/remote-cache/test2/src/index.js`

## 4. 关键设计决策（ADR）

每条固定六字段：决策 / 替代 / 代价 / 证据 / 可复用规则 / 边界·反模式。

### ADR-1 · t1: 用 Earthly 自身构建并发布 rpm 包

- **决策**：用 Earthly 自身构建并发布 rpm 包
- **替代**：用独立 CI 脚本或 Makefile 打包
- **代价**：发布依赖 Earthly 与 AWS 凭据
- **证据**：`release/yum-repo/README.md:44`
- **可复用规则**：发布流程用同一构建工具自举，减少工具链分叉
- **边界/反模式**：仅适合已稳定运行该工具的团队；首次引导或工具故障时不可用

### ADR-2 · t2: 发布步骤拆成可独立执行的子目标

- **决策**：发布步骤拆成可独立执行的子目标
- **替代**：单一整体发布脚本
- **代价**：需人工保证子步骤顺序与状态一致
- **证据**：`release/yum-repo/README.md:52`
- **可复用规则**：把长发布流程拆成可单独重跑的子目标，便于失败恢复
- **边界/反模式**：子步骤有强状态依赖时拆分反而增加一致性风险

### ADR-3 · t3: 凭据存于 Earthly secret store 而非明文

- **决策**：凭据存于 Earthly secret store 而非明文
- **替代**：在仓库或环境变量中直接放 AWS 密钥
- **代价**：发布者需额外配置 secret 访问权限
- **证据**：`release/yum-repo/README.md:26`
- **可复用规则**：发布凭据集中托管于密钥存储，按角色授权访问
- **边界/反模式**：本地一次性调试场景下密钥存储配置成本可能高于收益

### ADR-4 · t4: 按平台参数化打包，支持全平台或单平台

- **决策**：按平台参数化打包，支持全平台或单平台
- **替代**：为每个平台维护独立打包脚本
- **代价**：平台参数需在调用方正确传入
- **证据**：`release/yum-repo/README.md:60`
- **可复用规则**：用参数化目标覆盖多平台产物，避免脚本复制
- **边界/反模式**：平台差异超出参数范围（如不同打包器）时需分支处理

## 5. 扩展与改造路径

[未获得] 未识别到显式插件/注册点。

[判断] 新增能力的静态路径（需按实际代码复核）：

1. 在入口处接入参数/配置（入口候选：`cmd/debugger/main.go`, `cmd/earthly/main.go`, `examples/cache-command/npm/index.js`, `examples/cpp/src/main.cpp`, `examples/cutoff-optimization/src/main.cpp`, `examples/go-monorepo/services/one/main.go`, `examples/go-monorepo/services/two/main.go`, `examples/go/main.go`, `examples/js/src/index.js`, `examples/monorepo/js/index.js`, `examples/multiplatform-cross-compile/main.go`, `examples/react/src/index.js`, `examples/readme/go1/main.go`, `examples/readme/go2/main.go`, `examples/readme/proto/main.go`, `examples/rust/src/main.rs`, `examples/tutorial/go/part1/main.go`, `examples/tutorial/go/part2/main.go`, `examples/tutorial/go/part3/main.go`, `examples/tutorial/go/part4/main.go`, `examples/tutorial/go/part5/main.go`, `examples/tutorial/go/part6/main.go`, `examples/tutorial/js/part1/src/index.js`, `examples/tutorial/js/part2/src/index.js`, `examples/tutorial/js/part3/src/index.js`, `examples/tutorial/js/part4/src/index.js`, `examples/tutorial/js/part5/src/index.js`, `examples/tutorial/js/part6/app/src/index.js`, `examples/typescript-node/src/index.ts`, `scripts/unit-test-parser/main.go`, `tests/go-project/main.go`, `tests/remote-cache/test2/src/index.js`）；
2. 复用上表中的注册/分派结构，实现新的后端或适配器；
3. 补对应测试与文档，再走发布流程。

- 扩展文档：[未获得]
- 改造成本：[未获得] 需要先确认契约稳定性与测试覆盖，本报告不估算人日。

## 6. 经验卡

### 经验 1 · 发布流程用同一构建工具自举，减少工具链分叉

- **证据**：`release/yum-repo/README.md:44`（来自 earthly/earthly）
- **适用边界**：仅适合已稳定运行该工具的团队；首次引导或工具故障时不可用
- **反模式**：在边界之外照搬「用 Earthly 自身构建并发布 rpm 包」，代价会变成「发布依赖 Earthly 与 AWS 凭据」
- **如果我来做**：先确认边界成立，再选择「用 Earthly 自身构建并发布 rpm 包」而非「用独立 CI 脚本或 Makefile 打包」

### 经验 2 · 把长发布流程拆成可单独重跑的子目标，便于失败恢复

- **证据**：`release/yum-repo/README.md:52`（来自 earthly/earthly）
- **适用边界**：子步骤有强状态依赖时拆分反而增加一致性风险
- **反模式**：在边界之外照搬「发布步骤拆成可独立执行的子目标」，代价会变成「需人工保证子步骤顺序与状态一致」
- **如果我来做**：先确认边界成立，再选择「发布步骤拆成可独立执行的子目标」而非「单一整体发布脚本」

### 经验 3 · 发布凭据集中托管于密钥存储，按角色授权访问

- **证据**：`release/yum-repo/README.md:26`（来自 earthly/earthly）
- **适用边界**：本地一次性调试场景下密钥存储配置成本可能高于收益
- **反模式**：在边界之外照搬「凭据存于 Earthly secret store 而非明文」，代价会变成「发布者需额外配置 secret 访问权限」
- **如果我来做**：先确认边界成立，再选择「凭据存于 Earthly secret store 而非明文」而非「在仓库或环境变量中直接放 AWS 密钥」

### 经验 4 · 用参数化目标覆盖多平台产物，避免脚本复制

- **证据**：`release/yum-repo/README.md:60`（来自 earthly/earthly）
- **适用边界**：平台差异超出参数范围（如不同打包器）时需分支处理
- **反模式**：在边界之外照搬「按平台参数化打包，支持全平台或单平台」，代价会变成「平台参数需在调用方正确传入」
- **如果我来做**：先确认边界成立，再选择「按平台参数化打包，支持全平台或单平台」而非「为每个平台维护独立打包脚本」

## 附录 A 证据索引与未知项

### A1. 代码证据索引

| id | 决策 | 证据 |
|---|---|---|
| t1 | 用 Earthly 自身构建并发布 rpm 包 | `release/yum-repo/README.md:44` |
| t2 | 发布步骤拆成可独立执行的子目标 | `release/yum-repo/README.md:52` |
| t3 | 凭据存于 Earthly secret store 而非明文 | `release/yum-repo/README.md:26` |
| t4 | 按平台参数化打包，支持全平台或单平台 | `release/yum-repo/README.md:60` |

- 置信度：med
- 架构范式标签：模块化

### A2. 外部资料

- 来源：deepwiki
- url：https://deepwiki.com/earthly/earthly
- fetched_at：2027-01-01T18:47:53Z
- sha256：`c0f91aca1c07a17074954f1dbb1cbf00d47baabbd4f698969ca8538413b755aa`
- 判定：miss — 正文仅含 2 个仓库内真实路径（阈值 3）→ 视为未索引/模板页
- 原文快照：`source.txt`（与判定元数据分文件存放）
- 结论：不可用（未索引）

### A3. 未获得项

- 依赖链许可证、模型权重/数据许可、CLA —— 未采集；
- issue/PR 响应质量、CI 运行结果 —— 未采集；
- roadmap、竞品对比、用户画像 —— 未采集；
**未获得的指标**：

- `used_by`：GitHub 无公开 API；L0 标注为未获得，不估算


## 附录 B 许可证 / 维护 / 工程 / 成本

### B1. 许可证与合规风险

[事实] 主许可证 **MPL-2.0**；组织类型 —；治理文档：有。

[未获得] 依赖链是否存在 GPL/AGPL、模型权重与数据集许可、CLA 要求；这些必须人工或由后续数据源补齐，本报告不给出「可商用」结论。

### B2. 维护状态与风险

[事实] 贡献者 105 人，Top1 占比 40.56%；近 90 天 / 365 天提交 1 / 1 次；最近提交距今 70 天，维护状态「active」。

- Top1 贡献者占比 40.56%，决策集中度需关注
- 外部架构资料未命中，架构判断主要依赖本地代码切片

### B3. 运行与工程体系

[事实] 仓库约 1,509 个文件、12.4 MiB；本次采集 20 个源码切片（tarball `d536a6ab85189076`）。
[事实] 语言构成：ANTLR 0.75%、Dockerfile 0.07%、Earthly 17.99%、Go 71.35%、JavaScript 0.02%、Python 1.09%、Shell 8.74%；硬件 vendors=[]、kernel_langs=[]。

[未获得] 构建脚本、依赖安装、测试体系、CI/CD、配置与 secret 管理未采集；本报告不能回答「能否在目标环境跑起来」。

**特征卡已知限制**：

- 证据来自 20 个源码切片的逐行扫描，未覆盖文件不计入
- issue_close_ratio_90d 需 search API，L0/L1 未调用
- cncf_or_foundation 与 Organization 的 org_type 细分需人工判定，置 null

### B4. 运行元数据与成本

| 项 | 值 |
|---|---|
| 仓库 | earthly/earthly |
| commit | `996e152f54aed191800168b4db20c47f923b716d` |
| 分析基准时间 (as-of) | 2027-01-01T11:12:25Z |
| 通道 / 领域 | classic / 未指定 |
| 请求档位 (requested_depth) | fast |
| **实际档位** (actual_depth) | fast |
| 降级原因 (reason) | baseline — 按通道基线 |
| 配额状态 (quota_state) | strong 0/1、fast 4/5（周起点 2026-12-28）；tokens 周 45597/2000000、月 0/6000000（月起点 2027-01-01） |
| 快照 sha256 | `de6f1d48b377b0b710a3991d5e6f0a6acad349dfe0d13fece14a1c4856bf2ff8` |
| 成本说明 | 本次 ¥0.0169（模型调用 1 次）；输入 7,147 tok / 命中 256 tok / 输出 383 tok |
| 累计 | 本周 ¥0.1205 / 53,127 tok；本月 ¥0.0169 / 7,530 tok |
| 单价 | deepseek-flash 输入未命中 ¥2/M · 缓存命中 ¥0.04/M · 输出 ¥8/M（官方中文页，核对 2026-11-03，取高峰价；低谷约为一半） |
| 口径 | 本次分析的成本（不含开发期重复调用）；账户累计见 cost；成本说明同 as-of 重跑不变（幂等优先）；两者不一致是设计，不是 bug |

**档位决策链路**：

1. L1 通道基线：classic → strong；自动链按 auto_default=fast 取更省档位 → fast（非 L4 人工 override）
2. 凭据：齐全
3. L2 周配额：fast 已用 4/5，未用满
4. L3 预算：估算 2566 × 安全系数 1.3 = 3335 tok（单选上限 120000），周 45597/2000000
5. 结论：实际档位 fast（按通道基线）

**上下文组装**（裁剪发生在调用之前）：

| 块 | 优先级 | 估算 token |
|---|---|---|
| featcard | 1 | 2,073 |
| readme | 2 | 493 |

- 丢弃：—
- 合计 2,566 / 上限 120,000

### B5. 特征卡摘要

- 卡文件：`data/featcards/earthly__earthly__996e152f54aed191800168b4db20c47f923b716d.json`（schema 1.0）
- 入口文件：cmd/debugger/main.go, cmd/earthly/main.go, examples/cache-command/npm/index.js, examples/cpp/src/main.cpp, examples/cutoff-optimization/src/main.cpp, examples/go-monorepo/services/one/main.go, examples/go-monorepo/services/two/main.go, examples/go/main.go, examples/js/src/index.js, examples/monorepo/js/index.js, examples/multiplatform-cross-compile/main.go, examples/react/src/index.js, examples/readme/go1/main.go, examples/readme/go2/main.go, examples/readme/proto/main.go, examples/rust/src/main.rs, examples/tutorial/go/part1/main.go, examples/tutorial/go/part2/main.go, examples/tutorial/go/part3/main.go, examples/tutorial/go/part4/main.go, examples/tutorial/go/part5/main.go, examples/tutorial/go/part6/main.go, examples/tutorial/js/part1/src/index.js, examples/tutorial/js/part2/src/index.js, examples/tutorial/js/part3/src/index.js, examples/tutorial/js/part4/src/index.js, examples/tutorial/js/part5/src/index.js, examples/tutorial/js/part6/app/src/index.js, examples/typescript-node/src/index.ts, scripts/unit-test-parser/main.go, tests/go-project/main.go, tests/remote-cache/test2/src/index.js
- 最大目录深度：10；monorepo：是
- 源码切片：20 个文件（tarball `d536a6ab85189076`）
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

- 硬件：vendors=[]、arch_gates=[]、kernel_langs=[]
- 治理文档：是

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
| Star / Fork | 12,058 / 464 |
| 被依赖 (Used by) | — |
| 贡献者 / Top1 占比 | 105 / 40.56% |
| Top10 贡献集中度 | 88.88% |
| 90 天 / 365 天提交 | 1 / 1 |
| 最近提交 / 距今天数 | 2026-10-23T22:13:43Z / 70 |
| 维护状态 | active |
| 项目年龄 / 发布数(365d) | 2,486 天 / 0 |
| 组织类型 / 许可证 | — / MPL-2.0 |
| 文件数 / 体积 | 1,509 / 12.4 MiB |
| 内部模块依赖边 | 0 |

**语言构成**：ANTLR 0.75%、Dockerfile 0.07%、Earthly 17.99%、Go 71.35%、JavaScript 0.02%、Python 1.09%、Shell 8.74%

**模块体量 Top10**

| 模块 | 文件数 | 字节 |
|---|---|---|
| docs | 123 | 3,638,635 |
| util | 138 | 3,167,510 |
| examples | 413 | 1,949,179 |
| img | 4 | 1,340,684 |
| ast | 86 | 727,778 |
| tests | 406 | 541,513 |
| . | 18 | 337,476 |
| earthfile2llb | 24 | 267,728 |
| .github | 42 | 160,743 |
| cmd | 27 | 151,765 |

**未获得的指标**：

- `used_by`：GitHub 无公开 API；L0 标注为未获得，不估算
