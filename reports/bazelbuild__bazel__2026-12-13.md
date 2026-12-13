# bazelbuild/bazel 深度分析

> 阅读档位：选型尽调（profile=adoption_due_diligence）
> 注意力预算：定位 15 / 架构 15 / 抽象 10 / ADR 10 / 扩展 5 / 经验卡 0 / 工程维护 45
> 证据约定：[事实] 确定性提取 · [判断] 有 file:line 或文档锚点 · [未获得] 当前未采集

## 导读

> **是什么**：a fast, scalable, multi-language and extensible build system
> **架构一句话**：[判断] 顶层以 `docs`、`src`、`third_party` 为主，入口为 `src/main/cpp/main.cc`（静态结构判断，未做动态跟踪）。
> **最大风险**：Top1 贡献者占比 4.08%，决策集中度需关注
> **不适合**：需要稳定 API/长期支持承诺的场景，请先核对发布节奏与维护状态；依赖链许可证与权重许可能力当前未采集，不能据此做出商用结论。

## 1. 项目定位与目标

[事实] bazelbuild/bazel 属于 `frontend` 领域、`classic` 通道，主语言 Java（83%），26,208 stars / 4,752 forks。

[事实] 项目自述：a fast, scalable, multi-language and extensible build system。

[事实] README 摘要：This folder contains two tools: `aggregate-ddi` and `generate-modmap`. These tools are designed to facilitate the processing of C++20 modules information and direct dependent information (DDI). They can aggregate module information, process dependencies, and generate module maps for use in C++20 modular projects. The format of DDI content is p1689. for example, { "revision": 0, "rules": [ { "primary-output": "path/to/a.pcm",。

- **目标用户**：[判断] 终端用户与性能调优人员
- **替代方案与差异**：[未获得] 本次未采集竞品对比与 roadmap，不得据此推断「没有替代品」。
- **不解决什么**：[未获得] 没有路线图与 issue 语料，无法可靠界定能力边界。

[判断] 阶段信号：仓库已存在 4,567 天，近一年发布 68 个版本，最近提交距今 1 天，维护状态「active」。这只说明是否仍在维护，不等于成熟度结论。

## 2. 架构全景

### 2.1 上下文边界

[判断] 架构说明文档：`README.md`, `examples/java-starlark/README.md`, `examples/shell/README.md`, `scripts/docs/README.md`, `scripts/packages/chocolatey/ReadMe.md`；边界结论来自文档与目录结构，未经运行验证。
[事实] 硬件/内核线索：vendors=[]、kernel_langs=[]。

### 2.2 模块职责

| 模块 | 文件数 | 职责（启发式） |
|---|---:|---|
| `docs` | 6,973 | 文档 |
| `src` | 6,351 | 核心实现 |
| `third_party` | 1,153 | 业务实现（职责需人工确认） |
| `.` | 31 | 业务实现（职责需人工确认） |
| `scripts` | 111 | 脚本与工具 |

### 2.3 一次调用的路径（运行时视图）

[判断] 静态推断：`src/main/cpp/main.cc`, `src/tools/remote/src/main/cpp/testonly_output_service/main.cc`, `tools/cpp/modules_tools/aggregate-ddi/main.cc`, `tools/cpp/modules_tools/generate-modmap/main.cc` → 输出。内部 import 边约 0 条，只用于判断调用方向；**未做运行时跟踪**，参数与分支需读源码确认。

### 2.4 数据与控制流

[未获得] 未检测到并行/缓存轴证据；不代表项目中不存在。

```mermaid
graph TD
  A[无可提取的内部模块依赖边]
```

## 3. 核心抽象与契约

[未获得] 本次源码切片未识别到显式接口/注册模式；这不等于项目没有抽象层，只说明当前采集粒度不足。

入口候选（可作为契约阅读起点）：`src/main/cpp/main.cc`、`src/tools/remote/src/main/cpp/testonly_output_service/main.cc`、`tools/cpp/modules_tools/aggregate-ddi/main.cc`、`tools/cpp/modules_tools/generate-modmap/main.cc`

## 4. 关键设计决策（ADR）

每条固定六字段：决策 / 替代 / 代价 / 证据 / 可复用规则 / 边界·反模式。

### ADR-1 · t1: 采用标准 P1689 DDI JSON 作为模块信息交换格式

- **决策**：采用标准 P1689 DDI JSON 作为模块信息交换格式
- **替代**：自定义私有模块依赖描述格式
- **代价**：需解析标准 JSON 并兼容其版本演进
- **证据**：`tools/cpp/modules_tools/README.md:9`
- **可复用规则**：跨工具交换数据优先选公开标准格式而非私有格式
- **边界/反模式**：标准格式字段冗余或版本不稳定时，私有紧凑格式更合适

### ADR-2 · t2: 拆分为 aggregate-ddi 与 generate-modmap 两个单一职责工具

- **决策**：拆分为 aggregate-ddi 与 generate-modmap 两个单一职责工具
- **替代**：单个工具同时聚合依赖并生成模块映射
- **代价**：需两次进程调用与中间文件传递
- **证据**：`tools/cpp/modules_tools/README.md:5`
- **可复用规则**：构建流水线按阶段拆小工具，便于单独测试与复用
- **边界/反模式**：阶段间数据量极大或延迟敏感时，合并为单进程更优

### ADR-3 · t3: 模块映射生成按编译器类型参数化输出

- **决策**：模块映射生成按编译器类型参数化输出
- **替代**：为每种编译器维护独立生成器
- **代价**：单工具内需维护 clang/gcc/msvc-cl 分支
- **证据**：`tools/cpp/modules_tools/README.md:63`
- **可复用规则**：多后端差异用参数化分支收敛到单一入口
- **边界/反模式**：各编译器语义差异过大时，参数化分支会退化为难维护的巨型 switch

## 5. 扩展与改造路径

[未获得] 未识别到显式插件/注册点。

[判断] 新增能力的静态路径（需按实际代码复核）：

1. 在入口处接入参数/配置（入口候选：`src/main/cpp/main.cc`, `src/tools/remote/src/main/cpp/testonly_output_service/main.cc`, `tools/cpp/modules_tools/aggregate-ddi/main.cc`, `tools/cpp/modules_tools/generate-modmap/main.cc`, `src`, `scripts`）；
2. 复用上表中的注册/分派结构，实现新的后端或适配器；
3. 补对应测试与文档，再走发布流程。

- 扩展文档：[未获得]
- 改造成本：[未获得] 需要先确认契约稳定性与测试覆盖，本报告不估算人日。

## 6. 经验卡

### 经验 1 · 跨工具交换数据优先选公开标准格式而非私有格式

- **证据**：`tools/cpp/modules_tools/README.md:9`（来自 bazelbuild/bazel）
- **适用边界**：标准格式字段冗余或版本不稳定时，私有紧凑格式更合适
- **反模式**：在边界之外照搬「采用标准 P1689 DDI JSON 作为模块信息交换格式」，代价会变成「需解析标准 JSON 并兼容其版本演进」
- **如果我来做**：先确认边界成立，再选择「采用标准 P1689 DDI JSON 作为模块信息交换格式」而非「自定义私有模块依赖描述格式」

### 经验 2 · 构建流水线按阶段拆小工具，便于单独测试与复用

- **证据**：`tools/cpp/modules_tools/README.md:5`（来自 bazelbuild/bazel）
- **适用边界**：阶段间数据量极大或延迟敏感时，合并为单进程更优
- **反模式**：在边界之外照搬「拆分为 aggregate-ddi 与 generate-modmap 两个单一职责工具」，代价会变成「需两次进程调用与中间文件传递」
- **如果我来做**：先确认边界成立，再选择「拆分为 aggregate-ddi 与 generate-modmap 两个单一职责工具」而非「单个工具同时聚合依赖并生成模块映射」

### 经验 3 · 多后端差异用参数化分支收敛到单一入口

- **证据**：`tools/cpp/modules_tools/README.md:63`（来自 bazelbuild/bazel）
- **适用边界**：各编译器语义差异过大时，参数化分支会退化为难维护的巨型 switch
- **反模式**：在边界之外照搬「模块映射生成按编译器类型参数化输出」，代价会变成「单工具内需维护 clang/gcc/msvc-cl 分支」
- **如果我来做**：先确认边界成立，再选择「模块映射生成按编译器类型参数化输出」而非「为每种编译器维护独立生成器」

## 附录 A 证据索引与未知项

### A1. 代码证据索引

| id | 决策 | 证据 |
|---|---|---|
| t1 | 采用标准 P1689 DDI JSON 作为模块信息交换格式 | `tools/cpp/modules_tools/README.md:9` |
| t2 | 拆分为 aggregate-ddi 与 generate-modmap 两个单一职责工具 | `tools/cpp/modules_tools/README.md:5` |
| t3 | 模块映射生成按编译器类型参数化输出 | `tools/cpp/modules_tools/README.md:63` |

- 置信度：med
- 架构范式标签：广适配、模块化

### A2. 外部资料

- 来源：deepwiki
- url：https://deepwiki.com/bazelbuild/bazel
- fetched_at：2026-12-13T02:41:58Z
- sha256：`dc58f765c9251f0ed5db5254e8b1e3a66bf25df258ffda4f233548940cd1319a`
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

[事实] 主许可证 **Apache-2.0**；组织类型 —；治理文档：有。

[未获得] 依赖链是否存在 GPL/AGPL、模型权重与数据集许可、CLA 要求；这些必须人工或由后续数据源补齐，本报告不给出「可商用」结论。

### B2. 维护状态与风险

[事实] 贡献者 282 人，Top1 占比 4.08%；近 90 天 / 365 天提交 1,613 / 2,000 次；最近提交距今 1 天，维护状态「active」。

- Top1 贡献者占比 4.08%，决策集中度需关注
- 外部架构资料未命中，架构判断主要依赖本地代码切片

### B3. 运行与工程体系

[事实] 仓库约 14,938 个文件、243.2 MiB；本次采集 20 个源码切片（tarball `155069dce0a078ba`）。
[事实] 语言构成：Batchfile 0.00%、C 0.03%、C++ 3.22%、Go Template 0.00%、HTML 0.05%、Java 83.17%、Makefile 0.00%、Objective-C 0.02%、Objective-C++ 0.00%、PowerShell 0.03%、Python 7.35%、Rust 0.29%、Shell 5.77%、Starlark 0.04%、jq 0.01%；硬件 vendors=[]、kernel_langs=[]。

[未获得] 构建脚本、依赖安装、测试体系、CI/CD、配置与 secret 管理未采集；本报告不能回答「能否在目标环境跑起来」。

**特征卡已知限制**：

- 证据来自 20 个源码切片的逐行扫描，未覆盖文件不计入
- issue_close_ratio_90d 需 search API，L0/L1 未调用
- cncf_or_foundation 与 Organization 的 org_type 细分需人工判定，置 null

### B4. 运行元数据与成本

| 项 | 值 |
|---|---|
| 仓库 | bazelbuild/bazel |
| commit | `241f456ccc8c3114e1459b4e915d8a2573e27221` |
| 分析基准时间 (as-of) | 2026-12-13T02:41:47Z |
| 通道 / 领域 | classic / frontend |
| 请求档位 (requested_depth) | fast |
| **实际档位** (actual_depth) | fast |
| 降级原因 (reason) | baseline — 按通道基线 |
| 配额状态 (quota_state) | strong 0/1、fast 3/5（周起点 2026-12-07）；tokens 周 46832/2000000、月 102228/6000000（月起点 2026-12-01） |
| 快照 sha256 | `d3bf2daeaaea8d7d7ee2227d6f8697efae2e787102abc5760552fd2dedc09944` |
| 成本说明 | 本次 ¥0.0155（模型调用 1 次）；输入 6,770 tok / 命中 256 tok / 输出 312 tok |
| 累计 | 本周 ¥0.1168 / 53,914 tok；本月 ¥0.2458 / 109,310 tok |
| 单价 | deepseek-flash 输入未命中 ¥2/M · 缓存命中 ¥0.04/M · 输出 ¥8/M（官方中文页，核对 2026-11-03，取高峰价；低谷约为一半） |
| 口径 | 本次分析的成本（不含开发期重复调用）；账户累计见 cost；成本说明同 as-of 重跑不变（幂等优先）；两者不一致是设计，不是 bug |

**档位决策链路**：

1. L1 通道基线：classic → strong；自动链按 auto_default=fast 取更省档位 → fast（非 L4 人工 override）
2. 凭据：齐全
3. L2 周配额：fast 已用 3/5，未用满
4. L3 预算：估算 2355 × 安全系数 1.3 = 3061 tok（单选上限 120000），周 46832/2000000
5. 结论：实际档位 fast（按通道基线）

**上下文组装**（裁剪发生在调用之前）：

| 块 | 优先级 | 估算 token |
|---|---|---|
| featcard | 1 | 1,700 |
| readme | 2 | 655 |

- 丢弃：—
- 合计 2,355 / 上限 120,000

### B5. 特征卡摘要

- 卡文件：`data/featcards/bazelbuild__bazel__241f456ccc8c3114e1459b4e915d8a2573e27221.json`（schema 1.0）
- 入口文件：src/main/cpp/main.cc, src/tools/remote/src/main/cpp/testonly_output_service/main.cc, tools/cpp/modules_tools/aggregate-ddi/main.cc, tools/cpp/modules_tools/generate-modmap/main.cc
- 最大目录深度：18；monorepo：否
- 源码切片：20 个文件（tarball `155069dce0a078ba`）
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
| Star / Fork | 26,208 / 4,752 |
| 被依赖 (Used by) | — |
| 贡献者 / Top1 占比 | 282 / 4.08% |
| Top10 贡献集中度 | 31.97% |
| 90 天 / 365 天提交 | 1,613 / 2,000 |
| 最近提交 / 距今天数 | 2026-12-12T00:55:20Z / 1 |
| 维护状态 | active |
| 项目年龄 / 发布数(365d) | 4,567 天 / 68 |
| 组织类型 / 许可证 | — / Apache-2.0 |
| 文件数 / 体积 | 14,938 / 243.2 MiB |
| 内部模块依赖边 | 0 |

**语言构成**：Batchfile 0.00%、C 0.03%、C++ 3.22%、Go Template 0.00%、HTML 0.05%、Java 83.17%、Makefile 0.00%、Objective-C 0.02%、Objective-C++ 0.00%、PowerShell 0.03%、Python 7.35%、Rust 0.29%、Shell 5.77%、Starlark 0.04%、jq 0.01%

**模块体量 Top10**

| 模块 | 文件数 | 字节 |
|---|---|---|
| docs | 6,973 | 172,216,713 |
| src | 6,351 | 67,039,680 |
| third_party | 1,153 | 11,262,193 |
| . | 31 | 2,167,536 |
| scripts | 111 | 1,209,884 |
| tools | 212 | 782,876 |
| .github | 42 | 306,440 |
| examples | 59 | 32,974 |
| .bazelci | 3 | 23,429 |
| .gemini | 2 | 1,168 |

**未获得的指标**：

- `used_by`：GitHub 无公开 API；L0 标注为未获得，不估算
