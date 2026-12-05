# ClickHouse/ClickHouse 深度分析

> 阅读档位：选型尽调（profile=adoption_due_diligence）
> 注意力预算：定位 15 / 架构 15 / 抽象 10 / ADR 10 / 扩展 5 / 经验卡 0 / 工程维护 45
> 证据约定：[事实] 确定性提取 · [判断] 有 file:line 或文档锚点 · [未获得] 当前未采集

## 导读

> **是什么**：ClickHouse® is a real-time analytics database management system
> **架构一句话**：[判断] 顶层以 `docs`、`src`、`tests` 为主，入口为 `ci/docker/integration/mysql_golang_client/main.go`（静态结构判断，未做动态跟踪）。
> **最大风险**：Top1 贡献者占比 26.70%，决策集中度需关注
> **不适合**：需要稳定 API/长期支持承诺的场景，请先核对发布节奏与维护状态；依赖链许可证与权重许可能力当前未采集，不能据此做出商用结论。

## 1. 项目定位与目标

[事实] ClickHouse/ClickHouse 属于 `database` 领域、`classic` 通道，主语言 C++（67%），51,378 stars / 9,377 forks。

[事实] 项目自述：ClickHouse® is a real-time analytics database management system。

[事实] README 摘要：An experiment: how small can `src/Parsers` get when built on its own, for a browser? The motivating use case is the Web UI (`programs/server/play.html`), which today only has the lexer - `src/Parsers/Lexer.cpp` compiles to a 6 KB `.wasm` with no dependencies at all. A real parser additionally gives exact syntax errors with positions, parser-accurate syntax highlighting, the AST as JSON, and query pretty-printing, without a round trip to the server -。

- **目标用户**：[判断] 终端用户与性能调优人员
- **替代方案与差异**：[未获得] 本次未采集竞品对比与 roadmap，不得据此推断「没有替代品」。
- **不解决什么**：[未获得] 没有路线图与 issue 语料，无法可靠界定能力边界。

[判断] 阶段信号：仓库已存在 3,838 天，近一年发布 100 个版本，最近提交距今 0 天，维护状态「active」。这只说明是否仍在维护，不等于成熟度结论。

## 2. 架构全景

### 2.1 上下文边界

[判断] 架构说明文档：`ci/praktika/infrastructure/native/README.md`, `ci/praktika/orchestrator/README.md`, `docker/server/README.md`, `docs/README.md`, `programs/keeper-bench/README.md`；边界结论来自文档与目录结构，未经运行验证。
[事实] 硬件/内核线索：vendors=[amd]、kernel_langs=[]。

### 2.2 模块职责

| 模块 | 文件数 | 职责（启发式） |
|---|---:|---|
| `docs` | 31,736 | 文档 |
| `src` | 10,485 | 核心实现 |
| `tests` | 10,961 | 测试与用例 |
| `contrib` | 650 | 业务实现（职责需人工确认） |
| `programs` | 235 | 业务实现（职责需人工确认） |

### 2.3 一次调用的路径（运行时视图）

[判断] 静态推断：`ci/docker/integration/mysql_golang_client/main.go`, `ci/praktika/__main__.py`, `programs/main.cpp`, `src/Examples/main.cpp` → 输出。内部 import 边约 0 条，只用于判断调用方向；**未做运行时跟踪**，参数与分支需读源码确认。

### 2.4 数据与控制流

[事实] 缓存轴命中 paged（证据见附录 A）。

```mermaid
graph TD
  A[无可提取的内部模块依赖边]
```

## 3. 核心抽象与契约

[未获得] 本次源码切片未识别到显式接口/注册模式；这不等于项目没有抽象层，只说明当前采集粒度不足。

入口候选（可作为契约阅读起点）：`ci/docker/integration/mysql_golang_client/main.go`、`ci/praktika/__main__.py`、`programs/main.cpp`、`src/Examples/main.cpp`

## 4. 关键设计决策（ADR）

每条固定六字段：决策 / 替代 / 代价 / 证据 / 可复用规则 / 边界·反模式。

### ADR-1 · t1: 独立 CMake 工程交叉编译 wasm32-wasip1

- **决策**：独立 CMake 工程交叉编译 wasm32-wasip1
- **替代**：并入主构建树统一配置
- **代价**：需单独工具链与 CI 镜像
- **证据**：`utils/wasm-parser/README.md:17`
- **可复用规则**：目标平台 ABI 与宿主不兼容时，拆独立构建单元而非在主树加分支
- **边界/反模式**：仅适合可独立裁剪的子模块；与主树共享大量配置时拆分反而增加维护成本

### ADR-2 · t2: 用 -fignore-exceptions 关闭异常展开

- **决策**：用 -fignore-exceptions 关闭异常展开
- **替代**：保留完整 C++ 异常与栈回溯
- **代价**：非 Poco 异常无法恢复，模块需重建
- **证据**：`utils/wasm-parser/README.md:96`
- **可复用规则**：错误以返回值而非抛出表达时，可关闭异常展开以省体积
- **边界/反模式**：依赖异常做控制流或需捕获任意类型的代码不适用

### ADR-3 · t3: setjmp 边界单独翻译单元置于 LTO 之外

- **决策**：setjmp 边界单独翻译单元置于 LTO 之外
- **替代**：全部代码参与 LTO 合并优化
- **代价**：牺牲该单元的内联优化机会
- **证据**：`utils/wasm-parser/README.md:110`
- **可复用规则**：LTO 会破坏特定 lowering 的代码，应隔离为独立翻译单元
- **边界/反模式**：仅针对依赖 lowering 语义的少数文件；普通代码隔离会损失优化

### ADR-4 · t4: 格式化与 AST JSON 打包为可选开关

- **决策**：格式化与 AST JSON 打包为可选开关
- **替代**：按语句族细粒度裁剪功能
- **代价**：关闭即失去 AST 与格式化，无法部分保留
- **证据**：`utils/wasm-parser/README.md:186`
- **可复用规则**：虚函数分发导致无法按调用点裁剪时，只能整体开关
- **边界/反模式**：存在虚函数表分发且链接器无法丢弃实现时成立；可静态分发的代码不适用

### ADR-5 · t5: 用 shim 头文件补齐 wasi-libc 缺失类型

- **决策**：用 shim 头文件补齐 wasi-libc 缺失类型
- **替代**：改写 Poco 源码去除依赖
- **代价**：重定义已有类型，存在布局风险
- **证据**：`utils/wasm-parser/README.md:170`
- **可复用规则**：上游库不可改时，用前置 include 路径的 shim 补类型
- **边界/反模式**：仅当所有头文件一致包含该 shim 且不传给 libc 时安全；涉及运行时交互则不可

### ADR-6 · t6: 以 brotli 压缩后体积作为体积预算基准

- **决策**：以 brotli 压缩后体积作为体积预算基准
- **替代**：以原始字节数设上限
- **代价**：需维护多压缩格式对照表
- **证据**：`utils/wasm-parser/README.md:130`
- **可复用规则**：分发体积按实际传输编码衡量，而非未压缩大小
- **边界/反模式**：仅适合经 HTTP 内容协商分发的产物；本地加载场景不适用

## 5. 扩展与改造路径

[未获得] 未识别到显式插件/注册点。

[判断] 新增能力的静态路径（需按实际代码复核）：

1. 在入口处接入参数/配置（入口候选：`ci/docker/integration/mysql_golang_client/main.go`, `ci/praktika/__main__.py`, `programs/main.cpp`, `src/Examples/main.cpp`, `src`）；
2. 复用上表中的注册/分派结构，实现新的后端或适配器；
3. 补对应测试与文档，再走发布流程。

- 扩展文档：[未获得]
- 改造成本：[未获得] 需要先确认契约稳定性与测试覆盖，本报告不估算人日。

## 6. 经验卡

### 经验 1 · 目标平台 ABI 与宿主不兼容时，拆独立构建单元而非在主树加分支

- **证据**：`utils/wasm-parser/README.md:17`（来自 ClickHouse/ClickHouse）
- **适用边界**：仅适合可独立裁剪的子模块；与主树共享大量配置时拆分反而增加维护成本
- **反模式**：在边界之外照搬「独立 CMake 工程交叉编译 wasm32-wasip1」，代价会变成「需单独工具链与 CI 镜像」
- **如果我来做**：先确认边界成立，再选择「独立 CMake 工程交叉编译 wasm32-wasip1」而非「并入主构建树统一配置」

### 经验 2 · 错误以返回值而非抛出表达时，可关闭异常展开以省体积

- **证据**：`utils/wasm-parser/README.md:96`（来自 ClickHouse/ClickHouse）
- **适用边界**：依赖异常做控制流或需捕获任意类型的代码不适用
- **反模式**：在边界之外照搬「用 -fignore-exceptions 关闭异常展开」，代价会变成「非 Poco 异常无法恢复，模块需重建」
- **如果我来做**：先确认边界成立，再选择「用 -fignore-exceptions 关闭异常展开」而非「保留完整 C++ 异常与栈回溯」

### 经验 3 · LTO 会破坏特定 lowering 的代码，应隔离为独立翻译单元

- **证据**：`utils/wasm-parser/README.md:110`（来自 ClickHouse/ClickHouse）
- **适用边界**：仅针对依赖 lowering 语义的少数文件；普通代码隔离会损失优化
- **反模式**：在边界之外照搬「setjmp 边界单独翻译单元置于 LTO 之外」，代价会变成「牺牲该单元的内联优化机会」
- **如果我来做**：先确认边界成立，再选择「setjmp 边界单独翻译单元置于 LTO 之外」而非「全部代码参与 LTO 合并优化」

### 经验 4 · 虚函数分发导致无法按调用点裁剪时，只能整体开关

- **证据**：`utils/wasm-parser/README.md:186`（来自 ClickHouse/ClickHouse）
- **适用边界**：存在虚函数表分发且链接器无法丢弃实现时成立；可静态分发的代码不适用
- **反模式**：在边界之外照搬「格式化与 AST JSON 打包为可选开关」，代价会变成「关闭即失去 AST 与格式化，无法部分保留」
- **如果我来做**：先确认边界成立，再选择「格式化与 AST JSON 打包为可选开关」而非「按语句族细粒度裁剪功能」

### 经验 5 · 上游库不可改时，用前置 include 路径的 shim 补类型

- **证据**：`utils/wasm-parser/README.md:170`（来自 ClickHouse/ClickHouse）
- **适用边界**：仅当所有头文件一致包含该 shim 且不传给 libc 时安全；涉及运行时交互则不可
- **反模式**：在边界之外照搬「用 shim 头文件补齐 wasi-libc 缺失类型」，代价会变成「重定义已有类型，存在布局风险」
- **如果我来做**：先确认边界成立，再选择「用 shim 头文件补齐 wasi-libc 缺失类型」而非「改写 Poco 源码去除依赖」

## 附录 A 证据索引与未知项

### A1. 代码证据索引

| id | 决策 | 证据 |
|---|---|---|
| t1 | 独立 CMake 工程交叉编译 wasm32-wasip1 | `utils/wasm-parser/README.md:17` |
| t2 | 用 -fignore-exceptions 关闭异常展开 | `utils/wasm-parser/README.md:96` |
| t3 | setjmp 边界单独翻译单元置于 LTO 之外 | `utils/wasm-parser/README.md:110` |
| t4 | 格式化与 AST JSON 打包为可选开关 | `utils/wasm-parser/README.md:186` |
| t5 | 用 shim 头文件补齐 wasi-libc 缺失类型 | `utils/wasm-parser/README.md:170` |
| t6 | 以 brotli 压缩后体积作为体积预算基准 | `utils/wasm-parser/README.md:130` |
| t7 | 用替换 chokepoint 而非构建真实实现来裁剪 | `utils/wasm-parser/README.md:158` |

- 置信度：med
- 架构范式标签：专用优化、模块化、深优化

### A2. 外部资料

- 来源：deepwiki
- url：https://deepwiki.com/ClickHouse/ClickHouse
- fetched_at：2026-12-05T19:12:06Z
- sha256：`8a866786004450bcc5665d0f08ca05dcbd8b3c5810845974874cc713dc95d86f`
- 判定：miss — 正文仅含 2 个仓库内真实路径（阈值 3）→ 视为未索引/模板页
- 原文快照：`source.txt`（与判定元数据分文件存放）
- 结论：不可用（未索引）

### A3. 未获得项

- 依赖链许可证、模型权重/数据许可、CLA —— 未采集；
- issue/PR 响应质量、CI 运行结果 —— 未采集；
- roadmap、竞品对比、用户画像 —— 未采集；
**本次降级来源**：

- `tree`（truncated）：树超过 GitHub 单次返回上限，结构指标为下界

**未获得的指标**：

- `used_by`：GitHub 无公开 API；L0 标注为未获得，不估算


## 附录 B 许可证 / 维护 / 工程 / 成本

### B1. 许可证与合规风险

[事实] 主许可证 **Apache-2.0**；组织类型 —；治理文档：有。

[未获得] 依赖链是否存在 GPL/AGPL、模型权重与数据集许可、CLA 要求；这些必须人工或由后续数据源补齐，本报告不给出「可商用」结论。

### B2. 维护状态与风险

[事实] 贡献者 310 人，Top1 占比 26.70%；近 90 天 / 365 天提交 2,000 / 2,000 次；最近提交距今 0 天，维护状态「active」。

- Top1 贡献者占比 26.70%，决策集中度需关注
- 外部架构资料未命中，架构判断主要依赖本地代码切片

### B3. 运行与工程体系

[事实] 仓库约 55,887 个文件、889.1 MiB；本次采集 20 个源码切片（tarball `8fab9c50b558d35d`）。
[事实] 语言构成：ANTLR 0.04%、Assembly 4.48%、C 1.17%、C# 0.01%、C++ 67.32%、CMake 0.88%、CSS 0.01%、Cap'n Proto 0.00%、Clojure 0.05%、Cuda 0.04%、DIGITAL Command Language 0.00%、Dockerfile 0.05%、GAP 0.00%、GDB 0.00%、Go 0.01%、HTML 1.20%、Java 0.07%、JavaScript 0.33%、Jinja 0.99%、Linker Script 0.00%、Makefile 0.00%、PHP 0.00%、PLpgSQL 0.00%、Pawn 0.00%、Perl 0.00%、Python 13.32%、Rust 0.28%、Shell 9.74%、TypeScript 0.00%、Vim Script 0.00%；硬件 vendors=[amd]、kernel_langs=[]。

[未获得] 构建脚本、依赖安装、测试体系、CI/CD、配置与 secret 管理未采集；本报告不能回答「能否在目标环境跑起来」。

**特征卡已知限制**：

- 证据来自 20 个源码切片的逐行扫描，未覆盖文件不计入
- issue_close_ratio_90d 需 search API，L0/L1 未调用
- cncf_or_foundation 与 Organization 的 org_type 细分需人工判定，置 null
- tree: truncated — 树超过 GitHub 单次返回上限，结构指标为下界

### B4. 运行元数据与成本

| 项 | 值 |
|---|---|
| 仓库 | ClickHouse/ClickHouse |
| commit | `c99cfd2a4bed3c9ae196812817a6c0340d2fac75` |
| 分析基准时间 (as-of) | 2026-12-05T12:02:11Z |
| 通道 / 领域 | classic / database |
| 请求档位 (requested_depth) | fast |
| **实际档位** (actual_depth) | fast |
| 降级原因 (reason) | baseline — 按通道基线 |
| 配额状态 (quota_state) | strong 0/1、fast 4/5（周起点 2026-11-30）；tokens 周 49250/2000000、月 41732/6000000（月起点 2026-12-01） |
| 快照 sha256 | `18ab0f6978e2e712545101f8017086b1ab09bfc3aea92f4b5382fc52e2d16413` |
| 成本说明 | 本次 ¥0.0311（模型调用 1 次）；输入 12,955 tok / 命中 256 tok / 输出 709 tok |
| 累计 | 本周 ¥0.1465 / 62,914 tok；本月 ¥0.1290 / 55,396 tok |
| 单价 | deepseek-flash 输入未命中 ¥2/M · 缓存命中 ¥0.04/M · 输出 ¥8/M（官方中文页，核对 2026-11-03，取高峰价；低谷约为一半） |
| 口径 | 本次分析的成本（不含开发期重复调用）；账户累计见 cost；成本说明同 as-of 重跑不变（幂等优先）；两者不一致是设计，不是 bug |

**档位决策链路**：

1. L1 通道基线：classic → strong；自动链按 auto_default=fast 取更省档位 → fast（非 L4 人工 override）
2. 凭据：齐全
3. L2 周配额：fast 已用 4/5，未用满
4. L3 预算：估算 7438 × 安全系数 1.3 = 9669 tok（单选上限 120000），周 49250/2000000
5. 结论：实际档位 fast（按通道基线）

**上下文组装**（裁剪发生在调用之前）：

| 块 | 优先级 | 估算 token |
|---|---|---|
| featcard | 1 | 1,993 |
| readme | 2 | 5,445 |

- 丢弃：—
- 合计 7,438 / 上限 120,000

### B5. 特征卡摘要

- 卡文件：`data/featcards/ClickHouse__ClickHouse__c99cfd2a4bed3c9ae196812817a6c0340d2fac75.json`（schema 1.0）
- 入口文件：ci/docker/integration/mysql_golang_client/main.go, ci/praktika/__main__.py, programs/main.cpp, src/Examples/main.cpp
- 最大目录深度：13；monorepo：是
- 源码切片：20 个文件（tarball `8fab9c50b558d35d`）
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
- 缓存 `paged` = true（证据 1 条）
  - `tests/performance/scripts/README.md:161` — `SeaweedFS's cross-request S3 chunk cache is disabled; the OS page cache and ClickHouse's intentionally test-controlled m`
- 缓存 `prefix_reuse` = false（无证据）
- 缓存 `radix` = false（无证据）

- 硬件：vendors=[amd]、arch_gates=[]、kernel_langs=[]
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
- tree: truncated — 树超过 GitHub 单次返回上限，结构指标为下界

### B6. 体检事实（确定性，零 LLM）

| 指标 | 值 |
|---|---|
| Star / Fork | 51,378 / 9,377 |
| 被依赖 (Used by) | — |
| 贡献者 / Top1 占比 | 310 / 26.70% |
| Top10 贡献集中度 | 50.07% |
| 90 天 / 365 天提交 | 2,000 / 2,000 |
| 最近提交 / 距今天数 | 2026-12-05T10:52:17Z / 0 |
| 维护状态 | active |
| 项目年龄 / 发布数(365d) | 3,838 天 / 100 |
| 组织类型 / 许可证 | — / Apache-2.0 |
| 文件数 / 体积 | 55,887 / 889.1 MiB |
| 内部模块依赖边 | 0 |

**语言构成**：ANTLR 0.04%、Assembly 4.48%、C 1.17%、C# 0.01%、C++ 67.32%、CMake 0.88%、CSS 0.01%、Cap'n Proto 0.00%、Clojure 0.05%、Cuda 0.04%、DIGITAL Command Language 0.00%、Dockerfile 0.05%、GAP 0.00%、GDB 0.00%、Go 0.01%、HTML 1.20%、Java 0.07%、JavaScript 0.33%、Jinja 0.99%、Linker Script 0.00%、Makefile 0.00%、PHP 0.00%、PLpgSQL 0.00%、Pawn 0.00%、Perl 0.00%、Python 13.32%、Rust 0.28%、Shell 9.74%、TypeScript 0.00%、Vim Script 0.00%

**模块体量 Top10**

| 模块 | 文件数 | 字节 |
|---|---|---|
| docs | 31,736 | 713,666,018 |
| src | 10,485 | 120,906,458 |
| tests | 10,961 | 44,492,970 |
| contrib | 650 | 23,439,849 |
| programs | 235 | 8,241,143 |
| ci | 590 | 7,477,479 |
| base | 945 | 6,158,399 |
| .claude | 103 | 3,115,520 |
| . | 24 | 3,101,479 |
| .github | 58 | 1,304,247 |

**本次降级来源**：

- `tree`（truncated）：树超过 GitHub 单次返回上限，结构指标为下界

**未获得的指标**：

- `used_by`：GitHub 无公开 API；L0 标注为未获得，不估算
