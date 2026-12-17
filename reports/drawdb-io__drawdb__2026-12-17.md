# drawdb-io/drawdb 深度分析

> 阅读档位：选型尽调（profile=adoption_due_diligence）
> 注意力预算：定位 15 / 架构 15 / 抽象 10 / ADR 10 / 扩展 5 / 经验卡 0 / 工程维护 45
> 证据约定：[事实] 确定性提取 · [判断] 有 file:line 或文档锚点 · [未获得] 当前未采集

## 导读

> **是什么**：Free, simple, and intuitive online database diagram editor and SQL generator.
> **架构一句话**：[判断] 顶层以 `src`、`.`、`public` 为主，入口为 `src/config/index.js`（静态结构判断，未做动态跟踪）。
> **最大风险**：Top1 贡献者占比 69.36%，决策集中度需关注
> **不适合**：需要稳定 API/长期支持承诺的场景，请先核对发布节奏与维护状态；依赖链许可证与权重许可能力当前未采集，不能据此做出商用结论。

## 1. 项目定位与目标

[事实] drawdb-io/drawdb 属于 `未指定` 领域、`classic` 通道，主语言 JavaScript（99%），40,520 stars / 3,398 forks。

[事实] 项目自述：Free, simple, and intuitive online database diagram editor and SQL generator.。

[事实] README 摘要：DrawDB is a robust and user-friendly database entity relationship diagram (ERD) editor right in your browser. Build diagrams with a few clicks, export and import SQL scripts, generate migrations, customize your editor, and more without creating an account. See the full set of features on here. git clone https://github.com/drawdb-io/drawdb cd drawdb npm install npm run dev git clone https://github.com/drawdb-io/drawdb cd drawdb。

- **目标用户**：[判断] 终端用户与性能调优人员
- **替代方案与差异**：[未获得] 本次未采集竞品对比与 roadmap，不得据此推断「没有替代品」。
- **不解决什么**：[未获得] 没有路线图与 issue 语料，无法可靠界定能力边界。

[判断] 阶段信号：仓库已存在 1,250 天，近一年发布 1 个版本，最近提交距今 5 天，维护状态「active」。这只说明是否仍在维护，不等于成熟度结论。

## 2. 架构全景

### 2.1 上下文边界

[判断] 架构说明文档：`README.md`；边界结论来自文档与目录结构，未经运行验证。
[事实] 硬件/内核线索：vendors=[]、kernel_langs=[]。

### 2.2 模块职责

| 模块 | 文件数 | 职责（启发式） |
|---|---:|---|
| `src` | 281 | 核心实现 |
| `.` | 18 | 业务实现（职责需人工确认） |
| `public` | 4 | 业务实现（职责需人工确认） |
| `.github` | 5 | 业务实现（职责需人工确认） |
| `.husky` | 1 | 业务实现（职责需人工确认） |

### 2.3 一次调用的路径（运行时视图）

[判断] 静态推断：`src/config/index.js`, `src/hooks/index.js`, `src/icons/index.js`, `src/utils/exportSQL/index.js`, `src/utils/importFrom/schemaQuery/index.js`, `src/utils/importSQL/index.js` → 输出。内部 import 边约 0 条，只用于判断调用方向；**未做运行时跟踪**，参数与分支需读源码确认。

### 2.4 数据与控制流

[未获得] 未检测到并行/缓存轴证据；不代表项目中不存在。

```mermaid
graph TD
  A[无可提取的内部模块依赖边]
```

## 3. 核心抽象与契约

[未获得] 本次源码切片未识别到显式接口/注册模式；这不等于项目没有抽象层，只说明当前采集粒度不足。

入口候选（可作为契约阅读起点）：`src/config/index.js`、`src/hooks/index.js`、`src/icons/index.js`、`src/utils/exportSQL/index.js`、`src/utils/importFrom/schemaQuery/index.js`、`src/utils/importSQL/index.js`

## 4. 关键设计决策（ADR）

每条固定六字段：决策 / 替代 / 代价 / 证据 / 可复用规则 / 边界·反模式。

### ADR-1 · t1: 分享功能拆为独立可选后端服务

- **决策**：分享功能拆为独立可选后端服务
- **替代**：前端内置存储与分享后端
- **代价**：需额外部署 server 并配置环境变量
- **证据**：`README.md:47`
- **可复用规则**：把可选的重服务拆出主仓，主产品保持零依赖可运行
- **边界/反模式**：分享是核心卖点时，拆分会让默认体验残缺

### ADR-2 · t2: 后端地址用运行时环境变量注入

- **决策**：后端地址用运行时环境变量注入
- **替代**：构建时写死后端 URL
- **代价**：镜像需在启动时正确传入变量
- **证据**：`README.md:53`
- **可复用规则**：运行时注入外部依赖地址，避免为换环境重新构建
- **边界/反模式**：纯静态托管且无容器编排时，运行时注入难以落地

### ADR-3 · t3: CI 在 Node 20/22 双版本矩阵上构建

- **决策**：CI 在 Node 20/22 双版本矩阵上构建
- **替代**：只锁定单一 Node 版本
- **代价**：CI 时长翻倍，需维护两套兼容
- **证据**：`.github/workflows/build.yml:14`
- **可复用规则**：对库或前端产物用多版本矩阵验证兼容性
- **边界/反模式**：强依赖特定运行时特性的服务，多版本矩阵收益低

### ADR-4 · t4: CI 只跑 lint 与 vite build，不跑测试

- **决策**：CI 只跑 lint 与 vite build，不跑测试
- **替代**：在 CI 中加入单元测试与端到端测试
- **代价**：回归缺陷只能靠人工与社区反馈发现
- **证据**：`.github/workflows/build.yml:26`
- **可复用规则**：轻量前端项目可先用 lint+build 守住最低质量线
- **边界/反模式**：核心逻辑复杂或多人协作时，缺测试会放大回归风险

### ADR-5 · t5: Docker 镜像同时构建 amd64 与 arm64

- **决策**：Docker 镜像同时构建 amd64 与 arm64
- **替代**：只发布单一 amd64 镜像
- **代价**：需 QEMU 模拟，构建时间与资源开销上升
- **证据**：`.github/workflows/docker.yml:33`
- **可复用规则**：面向自托管用户时，多架构镜像降低部署门槛
- **边界/反模式**：仅内部使用或单架构集群时，多架构构建是浪费

### ADR-6 · t6: 镜像仅在打 tag 时发布并同时打 latest

- **决策**：镜像仅在打 tag 时发布并同时打 latest
- **替代**：每次 push main 都发布镜像
- **代价**：latest 与主干存在滞后，需靠 tag 纪律
- **证据**：`.github/workflows/docker.yml:4`
- **可复用规则**：用 tag 触发发布，把发布节奏与主干提交解耦
- **边界/反模式**：需要持续交付最新构建的场景，tag 发布节奏过慢

## 5. 扩展与改造路径

[未获得] 未识别到显式插件/注册点。

[判断] 新增能力的静态路径（需按实际代码复核）：

1. 在入口处接入参数/配置（入口候选：`src/config/index.js`, `src/hooks/index.js`, `src/icons/index.js`, `src/utils/exportSQL/index.js`, `src/utils/importFrom/schemaQuery/index.js`, `src/utils/importSQL/index.js`, `src`）；
2. 复用上表中的注册/分派结构，实现新的后端或适配器；
3. 补对应测试与文档，再走发布流程。

- 扩展文档：`CONTRIBUTING.md`
- 改造成本：[未获得] 需要先确认契约稳定性与测试覆盖，本报告不估算人日。

## 6. 经验卡

### 经验 1 · 把可选的重服务拆出主仓，主产品保持零依赖可运行

- **证据**：`README.md:47`（来自 drawdb-io/drawdb）
- **适用边界**：分享是核心卖点时，拆分会让默认体验残缺
- **反模式**：在边界之外照搬「分享功能拆为独立可选后端服务」，代价会变成「需额外部署 server 并配置环境变量」
- **如果我来做**：先确认边界成立，再选择「分享功能拆为独立可选后端服务」而非「前端内置存储与分享后端」

### 经验 2 · 运行时注入外部依赖地址，避免为换环境重新构建

- **证据**：`README.md:53`（来自 drawdb-io/drawdb）
- **适用边界**：纯静态托管且无容器编排时，运行时注入难以落地
- **反模式**：在边界之外照搬「后端地址用运行时环境变量注入」，代价会变成「镜像需在启动时正确传入变量」
- **如果我来做**：先确认边界成立，再选择「后端地址用运行时环境变量注入」而非「构建时写死后端 URL」

### 经验 3 · 对库或前端产物用多版本矩阵验证兼容性

- **证据**：`.github/workflows/build.yml:14`（来自 drawdb-io/drawdb）
- **适用边界**：强依赖特定运行时特性的服务，多版本矩阵收益低
- **反模式**：在边界之外照搬「CI 在 Node 20/22 双版本矩阵上构建」，代价会变成「CI 时长翻倍，需维护两套兼容」
- **如果我来做**：先确认边界成立，再选择「CI 在 Node 20/22 双版本矩阵上构建」而非「只锁定单一 Node 版本」

### 经验 4 · 轻量前端项目可先用 lint+build 守住最低质量线

- **证据**：`.github/workflows/build.yml:26`（来自 drawdb-io/drawdb）
- **适用边界**：核心逻辑复杂或多人协作时，缺测试会放大回归风险
- **反模式**：在边界之外照搬「CI 只跑 lint 与 vite build，不跑测试」，代价会变成「回归缺陷只能靠人工与社区反馈发现」
- **如果我来做**：先确认边界成立，再选择「CI 只跑 lint 与 vite build，不跑测试」而非「在 CI 中加入单元测试与端到端测试」

### 经验 5 · 面向自托管用户时，多架构镜像降低部署门槛

- **证据**：`.github/workflows/docker.yml:33`（来自 drawdb-io/drawdb）
- **适用边界**：仅内部使用或单架构集群时，多架构构建是浪费
- **反模式**：在边界之外照搬「Docker 镜像同时构建 amd64 与 arm64」，代价会变成「需 QEMU 模拟，构建时间与资源开销上升」
- **如果我来做**：先确认边界成立，再选择「Docker 镜像同时构建 amd64 与 arm64」而非「只发布单一 amd64 镜像」

## 附录 A 证据索引与未知项

### A1. 代码证据索引

| id | 决策 | 证据 |
|---|---|---|
| t1 | 分享功能拆为独立可选后端服务 | `README.md:47` |
| t2 | 后端地址用运行时环境变量注入 | `README.md:53` |
| t3 | CI 在 Node 20/22 双版本矩阵上构建 | `.github/workflows/build.yml:14` |
| t4 | CI 只跑 lint 与 vite build，不跑测试 | `.github/workflows/build.yml:26` |
| t5 | Docker 镜像同时构建 amd64 与 arm64 | `.github/workflows/docker.yml:33` |
| t6 | 镜像仅在打 tag 时发布并同时打 latest | `.github/workflows/docker.yml:4` |
| t7 | 贡献流程要求 PR 原子化并说明设计决策 | `CONTRIBUTING.md:47` |
| t8 | 大功能需先与维护者沟通再动手 | `CONTRIBUTING.md:43` |

- 置信度：med
- 架构范式标签：广适配、模块化

### A2. 外部资料

- 来源：deepwiki
- url：https://deepwiki.com/drawdb-io/drawdb
- fetched_at：2026-12-17T17:10:19Z
- sha256：`38c9646d14863ec47ad04ab176e4a07c9af7d24cff8c45ed2529dbd0f7d289b2`
- 判定：hit — 正文含 6 个仓库内真实路径（阈值 3）
- 原文快照：`source.txt`（与判定元数据分文件存放）

### A3. 未获得项

- 依赖链许可证、模型权重/数据许可、CLA —— 未采集；
- issue/PR 响应质量、CI 运行结果 —— 未采集；
- roadmap、竞品对比、用户画像 —— 未采集；
**未获得的指标**：

- `used_by`：GitHub 无公开 API；L0 标注为未获得，不估算


## 附录 B 许可证 / 维护 / 工程 / 成本

### B1. 许可证与合规风险

[事实] 主许可证 **AGPL-3.0**；组织类型 —；治理文档：有。

[未获得] 依赖链是否存在 GPL/AGPL、模型权重与数据集许可、CLA 要求；这些必须人工或由后续数据源补齐，本报告不给出「可商用」结论。

### B2. 维护状态与风险

[事实] 贡献者 162 人，Top1 占比 69.36%；近 90 天 / 365 天提交 49 / 185 次；最近提交距今 5 天，维护状态「active」。

- Top1 贡献者占比 69.36%，决策集中度需关注

### B3. 运行与工程体系

[事实] 仓库约 309 个文件、3.6 MiB；本次采集 10 个源码切片（tarball `8944d6eb62bd7883`）。
[事实] 语言构成：CSS 0.51%、Dockerfile 0.04%、HTML 0.10%、JavaScript 99.35%；硬件 vendors=[]、kernel_langs=[]。

[未获得] 构建脚本、依赖安装、测试体系、CI/CD、配置与 secret 管理未采集；本报告不能回答「能否在目标环境跑起来」。

**特征卡已知限制**：

- 证据来自 10 个源码切片的逐行扫描，未覆盖文件不计入
- issue_close_ratio_90d 需 search API，L0/L1 未调用
- cncf_or_foundation 与 Organization 的 org_type 细分需人工判定，置 null

### B4. 运行元数据与成本

| 项 | 值 |
|---|---|
| 仓库 | drawdb-io/drawdb |
| commit | `19e1dc4fb8baf5972f5023f0f3b7f57a1b73d0f9` |
| 分析基准时间 (as-of) | 2026-12-17T09:57:36Z |
| 通道 / 领域 | classic / 未指定 |
| 请求档位 (requested_depth) | fast |
| **实际档位** (actual_depth) | fast |
| 降级原因 (reason) | baseline — 按通道基线 |
| 配额状态 (quota_state) | strong 0/1、fast 2/5（周起点 2026-12-14）；tokens 周 28611/2000000、月 137921/6000000（月起点 2026-12-01） |
| 快照 sha256 | `ba5a70f8cef24805e76f07e8a48f40510f233f43bb421105a8925f3a875eea74` |
| 成本说明 | 本次 ¥0.0175（模型调用 1 次）；输入 6,138 tok / 命中 256 tok / 输出 715 tok |
| 累计 | 本周 ¥0.0794 / 35,464 tok；本月 ¥0.3252 / 144,774 tok |
| 单价 | deepseek-flash 输入未命中 ¥2/M · 缓存命中 ¥0.04/M · 输出 ¥8/M（官方中文页，核对 2026-11-03，取高峰价；低谷约为一半） |
| 口径 | 本次分析的成本（不含开发期重复调用）；账户累计见 cost；成本说明同 as-of 重跑不变（幂等优先）；两者不一致是设计，不是 bug |

**档位决策链路**：

1. L1 通道基线：classic → strong；自动链按 auto_default=fast 取更省档位 → fast（非 L4 人工 override）
2. 凭据：齐全
3. L2 周配额：fast 已用 2/5，未用满
4. L3 预算：估算 3243 × 安全系数 1.3 = 4215 tok（单选上限 120000），周 28611/2000000
5. 结论：实际档位 fast（按通道基线）

**上下文组装**（裁剪发生在调用之前）：

| 块 | 优先级 | 估算 token |
|---|---|---|
| featcard | 1 | 1,057 |
| readme | 2 | 559 |
| source_files:.github/FUNDING.yml | 4 | 11 |
| source_files:.github/ISSUE_TEMPLATE/bug_report.md | 4 | 193 |
| source_files:.github/ISSUE_TEMPLATE/feature_request.md | 4 | 130 |
| source_files:.github/workflows/build.yml | 4 | 154 |
| source_files:.github/workflows/docker.yml | 4 | 209 |
| source_files:CONTRIBUTING.md | 4 | 930 |

- 丢弃：—
- 合计 3,243 / 上限 120,000

### B5. 特征卡摘要

- 卡文件：`data/featcards/drawdb-io__drawdb__19e1dc4fb8baf5972f5023f0f3b7f57a1b73d0f9.json`（schema 1.0）
- 入口文件：src/config/index.js, src/hooks/index.js, src/icons/index.js, src/utils/exportSQL/index.js, src/utils/importFrom/schemaQuery/index.js, src/utils/importSQL/index.js
- 最大目录深度：7；monorepo：否
- 源码切片：10 个文件（tarball `8944d6eb62bd7883`）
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

- 证据来自 10 个源码切片的逐行扫描，未覆盖文件不计入
- issue_close_ratio_90d 需 search API，L0/L1 未调用
- cncf_or_foundation 与 Organization 的 org_type 细分需人工判定，置 null

### B6. 体检事实（确定性，零 LLM）

| 指标 | 值 |
|---|---|
| Star / Fork | 40,520 / 3,398 |
| 被依赖 (Used by) | — |
| 贡献者 / Top1 占比 | 162 / 69.36% |
| Top10 贡献集中度 | 82.50% |
| 90 天 / 365 天提交 | 49 / 185 |
| 最近提交 / 距今天数 | 2026-12-12T19:00:23Z / 5 |
| 维护状态 | active |
| 项目年龄 / 发布数(365d) | 1,250 天 / 1 |
| 组织类型 / 许可证 | — / AGPL-3.0 |
| 文件数 / 体积 | 309 / 3.6 MiB |
| 内部模块依赖边 | 0 |

**语言构成**：CSS 0.51%、Dockerfile 0.04%、HTML 0.10%、JavaScript 99.35%

**模块体量 Top10**

| 模块 | 文件数 | 字节 |
|---|---|---|
| src | 281 | 3,106,934 |
| . | 18 | 539,239 |
| public | 4 | 113,664 |
| .github | 5 | 2,579 |
| .husky | 1 | 16 |

**未获得的指标**：

- `used_by`：GitHub 无公开 API；L0 标注为未获得，不估算
