# duckdb/duckdb 深度分析

> 阅读档位：选型尽调（profile=adoption_due_diligence）
> 注意力预算：定位 15 / 架构 15 / 抽象 10 / ADR 10 / 扩展 5 / 经验卡 0 / 工程维护 45
> 证据约定：[事实] 确定性提取 · [判断] 有 file:line 或文档锚点 · [未获得] 当前未采集

## 导读

> **是什么**：DuckDB is a high-performance analytical database system
> **架构一句话**：[判断] 顶层以 `data`、`test`、`extension` 为主，入口为 `examples/embedded-c++/main.cpp`（静态结构判断，未做动态跟踪）。
> **最大风险**：Top1 贡献者占比 31.68%，决策集中度需关注
> **不适合**：需要稳定 API/长期支持承诺的场景，请先核对发布节奏与维护状态；依赖链许可证与权重许可能力当前未采集，不能据此做出商用结论。

## 1. 项目定位与目标

[事实] duckdb/duckdb 属于 `未指定` 领域、`classic` 通道，主语言 C++（92%），43,961 stars / 4,321 forks。

[事实] 项目自述：DuckDB is a high-performance analytical database system。

[事实] README 摘要：DuckDB Swift is the native Swift API for DuckDB. It employs a modern Swift based API for clients across Apple, Linux and Windows platforms. DuckDB is a high-performance analytical database system. It is designed to be fast, reliable and easy to use. DuckDB provides a rich SQL dialect, with support far beyond basic SQL. DuckDB supports arbitrary and nested correlated subqueries, window functions, collations, complex types (arrays, structs), and more. For more information on the goals of DuckDB, please refer to the Why DuckDB page on our website.。

- **目标用户**：[未获得] 现有材料不足以判断目标用户
- **替代方案与差异**：[未获得] 本次未采集竞品对比与 roadmap，不得据此推断「没有替代品」。
- **不解决什么**：[未获得] 没有路线图与 issue 语料，无法可靠界定能力边界。

[判断] 阶段信号：仓库已存在 3,094 天，近一年发布 11 个版本，最近提交距今 0 天，维护状态「active」。这只说明是否仍在维护，不等于成熟度结论。

## 2. 架构全景

### 2.1 上下文边界

[判断] 架构说明文档：`.github/patches/extensions/README.md`, `README.md`, `api_spec/README.md`, `benchmark/README.md`, `benchmark/micro/parser/README.md`；边界结论来自文档与目录结构，未经运行验证。
[事实] 硬件/内核线索：vendors=[]、kernel_langs=[]。

### 2.2 模块职责

| 模块 | 文件数 | 职责（启发式） |
|---|---:|---|
| `data` | 1,913 | 业务实现（职责需人工确认） |
| `test` | 8,991 | 测试与用例 |
| `extension` | 1,266 | 业务实现（职责需人工确认） |
| `src` | 3,751 | 核心实现 |
| `third_party` | 657 | 业务实现（职责需人工确认） |

### 2.3 一次调用的路径（运行时视图）

[判断] 静态推断：`examples/embedded-c++/main.cpp`, `tools/cpp/example/main.cpp` → 输出。内部 import 边约 0 条，只用于判断调用方向；**未做运行时跟踪**，参数与分支需读源码确认。

### 2.4 数据与控制流

[未获得] 未检测到并行/缓存轴证据；不代表项目中不存在。

```mermaid
graph TD
  A[无可提取的内部模块依赖边]
```

## 3. 核心抽象与契约

[未获得] 本次源码切片未识别到显式接口/注册模式；这不等于项目没有抽象层，只说明当前采集粒度不足。

入口候选（可作为契约阅读起点）：`examples/embedded-c++/main.cpp`、`tools/cpp/example/main.cpp`

## 4. 关键设计决策（ADR）

每条固定六字段：决策 / 替代 / 代价 / 证据 / 可复用规则 / 边界·反模式。

### ADR-1 · t1: 以扩展机制承载可选功能

- **决策**：以扩展机制承载可选功能
- **替代**：全部功能编入单一内核
- **代价**：扩展需单独构建与版本匹配
- **证据**：`extension/README.md:1`
- **可复用规则**：可选能力走扩展边界，核心保持精简
- **边界/反模式**：功能强耦合核心执行路径时扩展反而增加复杂度

### ADR-2 · t2: 第三方库以源码形式内嵌

- **决策**：第三方库以源码形式内嵌
- **替代**：依赖系统包管理器动态链接
- **代价**：仓库体积与构建时间上升
- **证据**：`third_party/jemalloc/README.md:1`
- **可复用规则**：关键依赖内嵌源码以保证可复现构建
- **边界/反模式**：依赖需频繁安全更新时内嵌会拖慢修复

### ADR-3 · t3: 用 SQL 逻辑测试覆盖行为

- **决策**：用 SQL 逻辑测试覆盖行为
- **替代**：仅依赖单元测试
- **代价**：测试数据与运行时间开销大
- **证据**：`test/README.md:1`
- **可复用规则**：SQL 引擎以端到端逻辑测试锁定语义
- **边界/反模式**：性能与并发缺陷需额外基准和压力测试

## 5. 扩展与改造路径

[未获得] 未识别到显式插件/注册点。

[判断] 新增能力的静态路径（需按实际代码复核）：

1. 在入口处接入参数/配置（入口候选：`examples/embedded-c++/main.cpp`, `tools/cpp/example/main.cpp`, `src`）；
2. 复用上表中的注册/分派结构，实现新的后端或适配器；
3. 补对应测试与文档，再走发布流程。

- 扩展文档：[未获得]
- 改造成本：[未获得] 需要先确认契约稳定性与测试覆盖，本报告不估算人日。

## 6. 经验卡

### 经验 1 · 可选能力走扩展边界，核心保持精简

- **证据**：`extension/README.md:1`（来自 duckdb/duckdb）
- **适用边界**：功能强耦合核心执行路径时扩展反而增加复杂度
- **反模式**：在边界之外照搬「以扩展机制承载可选功能」，代价会变成「扩展需单独构建与版本匹配」
- **如果我来做**：先确认边界成立，再选择「以扩展机制承载可选功能」而非「全部功能编入单一内核」

### 经验 2 · 关键依赖内嵌源码以保证可复现构建

- **证据**：`third_party/jemalloc/README.md:1`（来自 duckdb/duckdb）
- **适用边界**：依赖需频繁安全更新时内嵌会拖慢修复
- **反模式**：在边界之外照搬「第三方库以源码形式内嵌」，代价会变成「仓库体积与构建时间上升」
- **如果我来做**：先确认边界成立，再选择「第三方库以源码形式内嵌」而非「依赖系统包管理器动态链接」

### 经验 3 · SQL 引擎以端到端逻辑测试锁定语义

- **证据**：`test/README.md:1`（来自 duckdb/duckdb）
- **适用边界**：性能与并发缺陷需额外基准和压力测试
- **反模式**：在边界之外照搬「用 SQL 逻辑测试覆盖行为」，代价会变成「测试数据与运行时间开销大」
- **如果我来做**：先确认边界成立，再选择「用 SQL 逻辑测试覆盖行为」而非「仅依赖单元测试」

## 附录 A 证据索引与未知项

### A1. 代码证据索引

| id | 决策 | 证据 |
|---|---|---|
| t1 | 以扩展机制承载可选功能 | `extension/README.md:1` |
| t2 | 第三方库以源码形式内嵌 | `third_party/jemalloc/README.md:1` |
| t3 | 用 SQL 逻辑测试覆盖行为 | `test/README.md:1` |

- 置信度：med
- 架构范式标签：模块化、通用优先

### A2. 外部资料

- 来源：deepwiki
- url：https://deepwiki.com/duckdb/duckdb
- fetched_at：2026-12-15T08:29:20Z
- sha256：`3dd4db8cab2dc3496cd73b9514c840eb617bd1bf6c6514c4bed2a80a9d4bfedb`
- 判定：hit — 正文含 5 个仓库内真实路径（阈值 3）
- 原文快照：`source.txt`（与判定元数据分文件存放）

### A3. 未获得项

- 依赖链许可证、模型权重/数据许可、CLA —— 未采集；
- issue/PR 响应质量、CI 运行结果 —— 未采集；
- roadmap、竞品对比、用户画像 —— 未采集；
**未获得的指标**：

- `used_by`：GitHub 无公开 API；L0 标注为未获得，不估算


## 附录 B 许可证 / 维护 / 工程 / 成本

### B1. 许可证与合规风险

[事实] 主许可证 **MIT**；组织类型 —；治理文档：有。

[未获得] 依赖链是否存在 GPL/AGPL、模型权重与数据集许可、CLA 要求；这些必须人工或由后续数据源补齐，本报告不给出「可商用」结论。

### B2. 维护状态与风险

[事实] 贡献者 336 人，Top1 占比 31.68%；近 90 天 / 365 天提交 2,000 / 2,000 次；最近提交距今 0 天，维护状态「active」。

- Top1 贡献者占比 31.68%，决策集中度需关注

### B3. 运行与工程体系

[事实] 仓库约 19,464 个文件、282.5 MiB；本次采集 20 个源码切片（tarball `d0bceb94a7d6cac5`）。
[事实] 语言构成：C 3.60%、C++ 91.55%、CMake 0.43%、CSS 0.01%、HTML 0.10%、Makefile 0.06%、Python 3.69%、Shell 0.06%、Swift 0.47%、TSQL 0.03%；硬件 vendors=[]、kernel_langs=[]。

[未获得] 构建脚本、依赖安装、测试体系、CI/CD、配置与 secret 管理未采集；本报告不能回答「能否在目标环境跑起来」。

**特征卡已知限制**：

- 证据来自 20 个源码切片的逐行扫描，未覆盖文件不计入
- issue_close_ratio_90d 需 search API，L0/L1 未调用
- cncf_or_foundation 与 Organization 的 org_type 细分需人工判定，置 null

### B4. 运行元数据与成本

| 项 | 值 |
|---|---|
| 仓库 | duckdb/duckdb |
| commit | `8514e744a368726a7d9aa62bb848c8ee23bf0ea1` |
| 分析基准时间 (as-of) | 2026-12-15T08:29:06Z |
| 通道 / 领域 | classic / 未指定 |
| 请求档位 (requested_depth) | fast |
| **实际档位** (actual_depth) | fast |
| 降级原因 (reason) | baseline — 按通道基线 |
| 配额状态 (quota_state) | strong 0/1、fast 0/5（周起点 2026-12-14）；tokens 周 0/2000000、月 109310/6000000（月起点 2026-12-01） |
| 快照 sha256 | `c3731666c55663b06ec832a9a144e51fdbb1217a6d55fbec2e13358a3e46a3a2` |
| 成本说明 | 本次 ¥0.0155（模型调用 1 次）；输入 6,734 tok / 命中 0 tok / 输出 256 tok |
| 累计 | 本周 ¥0.0155 / 6,990 tok；本月 ¥0.2613 / 116,300 tok |
| 单价 | deepseek-flash 输入未命中 ¥2/M · 缓存命中 ¥0.04/M · 输出 ¥8/M（官方中文页，核对 2026-11-03，取高峰价；低谷约为一半） |
| 口径 | 本次分析的成本（不含开发期重复调用）；账户累计见 cost；成本说明同 as-of 重跑不变（幂等优先）；两者不一致是设计，不是 bug |

**档位决策链路**：

1. L1 通道基线：classic → strong；自动链按 auto_default=fast 取更省档位 → fast（非 L4 人工 override）
2. 凭据：齐全
3. L2 周配额：fast 已用 0/5，未用满
4. L3 预算：估算 2414 × 安全系数 1.3 = 3138 tok（单选上限 120000），周 0/2000000
5. 结论：实际档位 fast（按通道基线）

**上下文组装**（裁剪发生在调用之前）：

| 块 | 优先级 | 估算 token |
|---|---|---|
| featcard | 1 | 1,627 |
| readme | 2 | 787 |

- 丢弃：—
- 合计 2,414 / 上限 120,000

### B5. 特征卡摘要

- 卡文件：`data/featcards/duckdb__duckdb__8514e744a368726a7d9aa62bb848c8ee23bf0ea1.json`（schema 1.0）
- 入口文件：examples/embedded-c++/main.cpp, tools/cpp/example/main.cpp
- 最大目录深度：13；monorepo：否
- 源码切片：20 个文件（tarball `d0bceb94a7d6cac5`）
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
| Star / Fork | 43,961 / 4,321 |
| 被依赖 (Used by) | — |
| 贡献者 / Top1 占比 | 336 / 31.68% |
| Top10 贡献集中度 | 68.05% |
| 90 天 / 365 天提交 | 2,000 / 2,000 |
| 最近提交 / 距今天数 | 2026-12-15T07:50:48Z / 0 |
| 维护状态 | active |
| 项目年龄 / 发布数(365d) | 3,094 天 / 11 |
| 组织类型 / 许可证 | — / MIT |
| 文件数 / 体积 | 19,464 / 282.5 MiB |
| 内部模块依赖边 | 0 |

**语言构成**：C 3.60%、C++ 91.55%、CMake 0.43%、CSS 0.01%、HTML 0.10%、Makefile 0.06%、Python 3.69%、Shell 0.06%、Swift 0.47%、TSQL 0.03%

**模块体量 Top10**

| 模块 | 文件数 | 字节 |
|---|---|---|
| data | 1,913 | 142,046,254 |
| test | 8,991 | 53,364,808 |
| extension | 1,266 | 40,000,036 |
| src | 3,751 | 34,808,744 |
| third_party | 657 | 15,530,687 |
| tools | 202 | 3,053,434 |
| benchmark | 2,076 | 2,319,167 |
| scripts | 175 | 1,807,382 |
| api_spec | 94 | 1,766,126 |
| .github | 299 | 1,213,895 |

**未获得的指标**：

- `used_by`：GitHub 无公开 API；L0 标注为未获得，不估算
