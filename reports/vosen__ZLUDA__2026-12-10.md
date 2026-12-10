# vosen/ZLUDA 深度分析

> 阅读档位：选型尽调（profile=adoption_due_diligence）
> 注意力预算：定位 15 / 架构 15 / 抽象 10 / ADR 10 / 扩展 5 / 经验卡 0 / 工程维护 45
> 证据约定：[事实] 确定性提取 · [判断] 有 file:line 或文档锚点 · [未获得] 当前未采集

## 导读

> **是什么**：CUDA on non-NVIDIA GPUs
> **架构一句话**：[判断] 顶层以 `ext`、`format`、`cuda_macros` 为主，入口为 `compiler/src/main.rs`（静态结构判断，未做动态跟踪）。
> **最大风险**：Top1 贡献者占比 76.99%，决策集中度需关注
> **不适合**：需要稳定 API/长期支持承诺的场景，请先核对发布节奏与维护状态；依赖链许可证与权重许可能力当前未采集，不能据此做出商用结论。

## 1. 项目定位与目标

[事实] vosen/ZLUDA 属于 `未指定` 领域、`classic` 通道，主语言 Rust（94%），15,273 stars / 987 forks。

[事实] 项目自述：CUDA on non-NVIDIA GPUs。

[事实] README 摘要：These are the AMD device libraries in bitcode form, distributed under the University of Illinois/NCSA Open Source License in LICENSE.txt.。

- **目标用户**：[判断] 模型工程师 / 推理基础设施开发者
- **替代方案与差异**：[未获得] 本次未采集竞品对比与 roadmap，不得据此推断「没有替代品」。
- **不解决什么**：[未获得] 没有路线图与 issue 语料，无法可靠界定能力边界。

[判断] 阶段信号：仓库已存在 2,531 天，近一年发布 74 个版本，最近提交距今 1 天，维护状态「active」。这只说明是否仍在维护，不等于成熟度结论。

## 2. 架构全景

### 2.1 上下文边界

[判断] 架构说明文档：`README.md`, `detours-sys/README.md`, `ext/detours/README.md`, `ext/detours/samples/README.TXT`, `ext/detours/samples/cping/ReadMe.Txt`；边界结论来自文档与目录结构，未经运行验证。
[事实] 硬件/内核线索：vendors=[amd, nvidia]、kernel_langs=[cuda, hip]。

### 2.2 模块职责

| 模块 | 文件数 | 职责（启发式） |
|---|---:|---|
| `ext` | 215 | 业务实现（职责需人工确认） |
| `format` | 15 | 业务实现（职责需人工确认） |
| `cuda_macros` | 13 | 原生内核与算子实现 |
| `ptx` | 467 | 业务实现（职责需人工确认） |
| `cuda_types` | 13 | 原生内核与算子实现 |

### 2.3 一次调用的路径（运行时视图）

[判断] 静态推断：`compiler/src/main.rs`, `cuda_check/src/main.rs`, `ext/detours/samples/dynamic_alloc/main.cpp`, `ext/detours/samples/echo/main.cpp`, `ext/detours/tests/main.cpp`, `ptxas/src/main.rs`, `xtask/src/main.rs`, `zluda64_server/src/main.rs`, `zluda_bindgen/src/main.rs`, `zluda_inject/src/main.rs`, `zluda_precompile/src/main.rs` → 输出。内部 import 边约 0 条，只用于判断调用方向；**未做运行时跟踪**，参数与分支需读源码确认。

### 2.4 数据与控制流

[未获得] 未检测到并行/缓存轴证据；不代表项目中不存在。

```mermaid
graph TD
  A[无可提取的内部模块依赖边]
```

## 3. 核心抽象与契约

[事实] 源码切片中命中以下模式（正则扫描，仅代表本次切片）：

| 模式 | 位置 | 说明 |
|---|---|---|
| `backend` | `cuda_macros/src/cudnn8.rs:2546` | 候选扩展/契约点 |
| `factory` | `ext/rocm_smi-sys/src/lib.rs:3368` | 候选扩展/契约点 |
| `adapter` | `zluda/src/impl/graphics.rs:16` | 候选扩展/契约点 |
| `backend` | `zluda_bindgen/src/main.rs:2084` | 候选扩展/契约点 |

[判断] 这些命中说明项目存在注册/适配/分派结构，但**未做 AST 分析**，无法确认继承关系与调用契约的完整性。

入口候选（可作为契约阅读起点）：`compiler/src/main.rs`、`cuda_check/src/main.rs`、`ext/detours/samples/dynamic_alloc/main.cpp`、`ext/detours/samples/echo/main.cpp`、`ext/detours/tests/main.cpp`、`ptxas/src/main.rs`、`xtask/src/main.rs`、`zluda64_server/src/main.rs`、`zluda_bindgen/src/main.rs`、`zluda_inject/src/main.rs`、`zluda_precompile/src/main.rs`

## 4. 关键设计决策（ADR）

每条固定六字段：决策 / 替代 / 代价 / 证据 / 可复用规则 / 边界·反模式。

### ADR-1 · t1: 用 Rust 重写 PTX→LLVM 编译器，而非复用 NVIDIA ptxas

- **决策**：用 Rust 重写 PTX→LLVM 编译器，而非复用 NVIDIA ptxas
- **替代**：直接调用厂商 ptxas 或复用 CUDA 工具链
- **代价**：需自行实现 PTX 解析与 LLVM 后端，维护成本高
- **证据**：`compiler/src/main.rs:1`
- **可复用规则**：跨厂商兼容层应自建编译前端，避免依赖被替代方的工具链
- **边界/反模式**：仅当目标指令集语义可完整映射时成立；语义缺口大时自研成本失控

### ADR-2 · t2: ptxas 桩程序直接复制输入到输出，不真正汇编

- **决策**：ptxas 桩程序直接复制输入到输出，不真正汇编
- **替代**：实现完整 ptxas 兼容汇编器
- **代价**：依赖真实编译在别处完成，桩仅满足调用方接口
- **证据**：`ptxas/src/main.rs:38`
- **可复用规则**：兼容层可先用空实现满足接口契约，再逐步替换为真实现
- **边界/反模式**：仅适合接口可观测性弱的工具；输出被校验的场景会暴露

### ADR-3 · t3: HIP 运行时懒加载，缺失驱动时回退默认架构 gfx1100

- **决策**：HIP 运行时懒加载，缺失驱动时回退默认架构 gfx1100
- **替代**：启动即强依赖 HIP 驱动，缺失则报错退出
- **代价**：无驱动环境下编译目标架构可能不匹配实际 GPU
- **证据**：`compiler/src/main.rs:14`
- **可复用规则**：可选硬件依赖应懒加载并提供默认回退，保证无设备可运行
- **边界/反模式**：回退默认值仅适合离线编译；需精确架构特化时不适用

### ADR-4 · t4: 提供 ignore-errors 开关，解析失败仍尝试产出

- **决策**：提供 ignore-errors 开关，解析失败仍尝试产出
- **替代**：遇未实现指令即硬失败
- **代价**：可能生成语义不完整的产物，错误被延后暴露
- **证据**：`compiler/src/main.rs:24`
- **可复用规则**：编译器应提供宽松模式以提升新指令集的前向兼容性
- **边界/反模式**：仅用于实验/调试；生产正确性要求高时须关闭

### ADR-5 · t5: 通过 detours 注入劫持 CUDA 库调用，而非改应用

- **决策**：通过 detours 注入劫持 CUDA 库调用，而非改应用
- **替代**：要求应用重新链接或改源码
- **代价**：依赖平台注入机制，跨平台与稳定性受限
- **证据**：`detours-sys/README.md:1`
- **可复用规则**：兼容层优先在动态库边界拦截，避免侵入上层应用
- **边界/反模式**：仅适合 Windows 等支持 detours 的平台；静态链接场景失效

### ADR-6 · t6: 绑定代码由 zluda_bindgen 自动生成并标注勿手改

- **决策**：绑定代码由 zluda_bindgen 自动生成并标注勿手改
- **替代**：手写 CUDA/cuDNN/ROCm 的 FFI 绑定
- **代价**：生成代码可读性差，需维护生成器本身
- **证据**：`cuda_macros/src/cudnn8.rs:1`
- **可复用规则**：大规模外部 API 绑定应代码生成，保证与头文件同步
- **边界/反模式**：API 面小或需精细手调 ABI 时，生成器反而增加复杂度

## 5. 扩展与改造路径

[事实] 可扩展点候选（与第 3 章同源，已排除测试目录）：

- `cuda_macros/src/cudnn8.rs:2546` → backend
- `ext/rocm_smi-sys/src/lib.rs:3368` → factory
- `zluda/src/impl/graphics.rs:16` → adapter
- `zluda_bindgen/src/main.rs:2084` → backend

[判断] 新增能力的静态路径（需按实际代码复核）：

1. 在入口处接入参数/配置（入口候选：`compiler/src/main.rs`, `cuda_check/src/main.rs`, `ext/detours/samples/dynamic_alloc/main.cpp`, `ext/detours/samples/echo/main.cpp`, `ext/detours/tests/main.cpp`, `ptxas/src/main.rs`, `xtask/src/main.rs`, `zluda64_server/src/main.rs`, `zluda_bindgen/src/main.rs`, `zluda_inject/src/main.rs`, `zluda_precompile/src/main.rs`, `cuda_macros`, `cuda_types`）；
2. 复用上表中的注册/分派结构，实现新的后端或适配器；
3. 补对应测试与文档，再走发布流程。

- 扩展文档：[未获得]
- 改造成本：[未获得] 需要先确认契约稳定性与测试覆盖，本报告不估算人日。

## 6. 经验卡

### 经验 1 · 跨厂商兼容层应自建编译前端，避免依赖被替代方的工具链

- **证据**：`compiler/src/main.rs:1`（来自 vosen/ZLUDA）
- **适用边界**：仅当目标指令集语义可完整映射时成立；语义缺口大时自研成本失控
- **反模式**：在边界之外照搬「用 Rust 重写 PTX→LLVM 编译器，而非复用 NVIDIA ptxas」，代价会变成「需自行实现 PTX 解析与 LLVM 后端，维护成本高」
- **如果我来做**：先确认边界成立，再选择「用 Rust 重写 PTX→LLVM 编译器，而非复用 NVIDIA ptxas」而非「直接调用厂商 ptxas 或复用 CUDA 工具链」

### 经验 2 · 兼容层可先用空实现满足接口契约，再逐步替换为真实现

- **证据**：`ptxas/src/main.rs:38`（来自 vosen/ZLUDA）
- **适用边界**：仅适合接口可观测性弱的工具；输出被校验的场景会暴露
- **反模式**：在边界之外照搬「ptxas 桩程序直接复制输入到输出，不真正汇编」，代价会变成「依赖真实编译在别处完成，桩仅满足调用方接口」
- **如果我来做**：先确认边界成立，再选择「ptxas 桩程序直接复制输入到输出，不真正汇编」而非「实现完整 ptxas 兼容汇编器」

### 经验 3 · 可选硬件依赖应懒加载并提供默认回退，保证无设备可运行

- **证据**：`compiler/src/main.rs:14`（来自 vosen/ZLUDA）
- **适用边界**：回退默认值仅适合离线编译；需精确架构特化时不适用
- **反模式**：在边界之外照搬「HIP 运行时懒加载，缺失驱动时回退默认架构 gfx1100」，代价会变成「无驱动环境下编译目标架构可能不匹配实际 GPU」
- **如果我来做**：先确认边界成立，再选择「HIP 运行时懒加载，缺失驱动时回退默认架构 gfx1100」而非「启动即强依赖 HIP 驱动，缺失则报错退出」

### 经验 4 · 编译器应提供宽松模式以提升新指令集的前向兼容性

- **证据**：`compiler/src/main.rs:24`（来自 vosen/ZLUDA）
- **适用边界**：仅用于实验/调试；生产正确性要求高时须关闭
- **反模式**：在边界之外照搬「提供 ignore-errors 开关，解析失败仍尝试产出」，代价会变成「可能生成语义不完整的产物，错误被延后暴露」
- **如果我来做**：先确认边界成立，再选择「提供 ignore-errors 开关，解析失败仍尝试产出」而非「遇未实现指令即硬失败」

### 经验 5 · 兼容层优先在动态库边界拦截，避免侵入上层应用

- **证据**：`detours-sys/README.md:1`（来自 vosen/ZLUDA）
- **适用边界**：仅适合 Windows 等支持 detours 的平台；静态链接场景失效
- **反模式**：在边界之外照搬「通过 detours 注入劫持 CUDA 库调用，而非改应用」，代价会变成「依赖平台注入机制，跨平台与稳定性受限」
- **如果我来做**：先确认边界成立，再选择「通过 detours 注入劫持 CUDA 库调用，而非改应用」而非「要求应用重新链接或改源码」

## 附录 A 证据索引与未知项

### A1. 代码证据索引

| id | 决策 | 证据 |
|---|---|---|
| t1 | 用 Rust 重写 PTX→LLVM 编译器，而非复用 NVIDIA ptxas | `compiler/src/main.rs:1` |
| t2 | ptxas 桩程序直接复制输入到输出，不真正汇编 | `ptxas/src/main.rs:38` |
| t3 | HIP 运行时懒加载，缺失驱动时回退默认架构 gfx1100 | `compiler/src/main.rs:14` |
| t4 | 提供 ignore-errors 开关，解析失败仍尝试产出 | `compiler/src/main.rs:24` |
| t5 | 通过 detours 注入劫持 CUDA 库调用，而非改应用 | `detours-sys/README.md:1` |
| t6 | 绑定代码由 zluda_bindgen 自动生成并标注勿手改 | `cuda_macros/src/cudnn8.rs:1` |
| t7 | hipblaslt 链接路径硬编码 /opt/rocm/lib | `ext/hipblaslt-sys/build.rs:5` |

- 置信度：med
- 架构范式标签：广适配、模块化、硬件耦合
- 模式 `backend`：`cuda_macros/src/cudnn8.rs:2546`
- 模式 `factory`：`ext/rocm_smi-sys/src/lib.rs:3368`
- 模式 `adapter`：`zluda/src/impl/graphics.rs:16`
- 模式 `backend`：`zluda_bindgen/src/main.rs:2084`

### A2. 外部资料

- 来源：deepwiki
- url：https://deepwiki.com/vosen/ZLUDA
- fetched_at：2026-12-10T01:24:51Z
- sha256：`1e3bc729289a4d6c9643d134ac4f00b307e818e9b6ba6b8361262f0e5c07a3c0`
- 判定：hit — 正文含 10 个仓库内真实路径（阈值 3）
- 原文快照：`source.txt`（与判定元数据分文件存放）

### A3. 未获得项

- 依赖链许可证、模型权重/数据许可、CLA —— 未采集；
- issue/PR 响应质量、CI 运行结果 —— 未采集；
- roadmap、竞品对比、用户画像 —— 未采集；
**未获得的指标**：

- `used_by`：GitHub 无公开 API；L0 标注为未获得，不估算


## 附录 B 许可证 / 维护 / 工程 / 成本

### B1. 许可证与合规风险

[事实] 主许可证 **Apache-2.0**；组织类型 personal；治理文档：未检出。

[未获得] 依赖链是否存在 GPL/AGPL、模型权重与数据集许可、CLA 要求；这些必须人工或由后续数据源补齐，本报告不给出「可商用」结论。

### B2. 维护状态与风险

[事实] 贡献者 18 人，Top1 占比 76.99%；近 90 天 / 365 天提交 12 / 73 次；最近提交距今 1 天，维护状态「active」。

- Top1 贡献者占比 76.99%，决策集中度需关注
- 未检出治理文档，贡献与决策流程可能不透明

### B3. 运行与工程体系

[事实] 仓库约 984 个文件、20.1 MiB；本次采集 19 个源码切片（tarball `90ccb32ac6356ee8`）。
[事实] 语言构成：C 0.87%、C# 0.01%、C++ 0.62%、Dockerfile 0.02%、LLVM 4.28%、Python 0.04%、Rust 94.16%；硬件 vendors=[amd, nvidia]、kernel_langs=[cuda, hip]。

[未获得] 构建脚本、依赖安装、测试体系、CI/CD、配置与 secret 管理未采集；本报告不能回答「能否在目标环境跑起来」。

**特征卡已知限制**：

- 证据来自 19 个源码切片的逐行扫描，未覆盖文件不计入
- issue_close_ratio_90d 需 search API，L0/L1 未调用
- cncf_or_foundation 与 Organization 的 org_type 细分需人工判定，置 null

### B4. 运行元数据与成本

| 项 | 值 |
|---|---|
| 仓库 | vosen/ZLUDA |
| commit | `d14b65b8ee8f766d2469080bcd0ee4a0c60ae0a9` |
| 分析基准时间 (as-of) | 2026-12-10T01:24:50Z |
| 通道 / 领域 | classic / 未指定 |
| 请求档位 (requested_depth) | fast |
| **实际档位** (actual_depth) | fast |
| 降级原因 (reason) | baseline — 按通道基线 |
| 配额状态 (quota_state) | strong 0/1、fast 1/5（周起点 2026-12-07）；tokens 周 14849/2000000、月 70245/6000000（月起点 2026-12-01） |
| 快照 sha256 | `c06284717e4ee884ac85ad396820fa75082b1fc6aca769950cebb843a3072243` |
| 成本说明 | 本次 ¥0.0307（模型调用 1 次）；输入 12,579 tok / 命中 256 tok / 输出 758 tok |
| 累计 | 本周 ¥0.0613 / 28,186 tok；本月 ¥0.1903 / 83,582 tok |
| 单价 | deepseek-flash 输入未命中 ¥2/M · 缓存命中 ¥0.04/M · 输出 ¥8/M（官方中文页，核对 2026-11-03，取高峰价；低谷约为一半） |
| 口径 | 本次分析的成本（不含开发期重复调用）；账户累计见 cost；成本说明同 as-of 重跑不变（幂等优先）；两者不一致是设计，不是 bug |

**档位决策链路**：

1. L1 通道基线：classic → strong；自动链按 auto_default=fast 取更省档位 → fast（非 L4 人工 override）
2. 凭据：齐全
3. L2 周配额：fast 已用 1/5，未用满
4. L3 预算：估算 6818 × 安全系数 1.3 = 8863 tok（单选上限 120000），周 14849/2000000
5. 结论：实际档位 fast（按通道基线）

**上下文组装**（裁剪发生在调用之前）：

| 块 | 优先级 | 估算 token |
|---|---|---|
| featcard | 1 | 1,814 |
| readme | 2 | 34 |
| source_files:compiler/src/main.rs | 4 | 1,508 |
| source_files:cuda_check/src/main.rs | 4 | 35 |
| source_files:cuda_macros/src/cudnn8.rs | 4 | 1,509 |
| source_files:ext/hipblaslt-sys/build.rs | 4 | 67 |
| source_files:ext/rocm_smi-sys/src/lib.rs | 4 | 1,510 |
| source_files:ptxas/src/main.rs | 4 | 341 |

- 丢弃：—
- 合计 6,818 / 上限 120,000

### B5. 特征卡摘要

- 卡文件：`data/featcards/vosen__ZLUDA__d14b65b8ee8f766d2469080bcd0ee4a0c60ae0a9.json`（schema 1.0）
- 入口文件：compiler/src/main.rs, cuda_check/src/main.rs, ext/detours/samples/dynamic_alloc/main.cpp, ext/detours/samples/echo/main.cpp, ext/detours/tests/main.cpp, ptxas/src/main.rs, xtask/src/main.rs, zluda64_server/src/main.rs, zluda_bindgen/src/main.rs, zluda_inject/src/main.rs, zluda_precompile/src/main.rs
- 最大目录深度：6；monorepo：是
- 源码切片：19 个文件（tarball `90ccb32ac6356ee8`）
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

- 硬件：vendors=[amd, nvidia]、arch_gates=[]、kernel_langs=[cuda, hip]
- 治理文档：否

**依赖图**（内部模块 import 边，节点/边排序后输出）

```mermaid
graph TD
  A[无可提取的内部模块依赖边]
```

**已知限制**：

- 证据来自 19 个源码切片的逐行扫描，未覆盖文件不计入
- issue_close_ratio_90d 需 search API，L0/L1 未调用
- cncf_or_foundation 与 Organization 的 org_type 细分需人工判定，置 null

### B6. 体检事实（确定性，零 LLM）

| 指标 | 值 |
|---|---|
| Star / Fork | 15,273 / 987 |
| 被依赖 (Used by) | — |
| 贡献者 / Top1 占比 | 18 / 76.99% |
| Top10 贡献集中度 | 98.62% |
| 90 天 / 365 天提交 | 12 / 73 |
| 最近提交 / 距今天数 | 2026-12-09T19:03:38Z / 1 |
| 维护状态 | active |
| 项目年龄 / 发布数(365d) | 2,531 天 / 74 |
| 组织类型 / 许可证 | personal / Apache-2.0 |
| 文件数 / 体积 | 984 / 20.1 MiB |
| 内部模块依赖边 | 0 |

**语言构成**：C 0.87%、C# 0.01%、C++ 0.62%、Dockerfile 0.02%、LLVM 4.28%、Python 0.04%、Rust 94.16%

**模块体量 Top10**

| 模块 | 文件数 | 字节 |
|---|---|---|
| ext | 215 | 6,636,468 |
| format | 15 | 6,136,058 |
| cuda_macros | 13 | 2,331,806 |
| ptx | 467 | 1,460,323 |
| cuda_types | 13 | 1,018,760 |
| nvapi | 3 | 861,020 |
| zluda_bindgen | 20 | 482,948 |
| . | 11 | 435,468 |
| ptx_parser | 4 | 265,297 |
| zluda | 52 | 257,566 |

**未获得的指标**：

- `used_by`：GitHub 无公开 API；L0 标注为未获得，不估算
