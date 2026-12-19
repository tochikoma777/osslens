# sqlmapproject/sqlmap 深度分析

> 阅读档位：选型尽调（profile=adoption_due_diligence）
> 注意力预算：定位 15 / 架构 15 / 抽象 10 / ADR 10 / 扩展 5 / 经验卡 0 / 工程维护 45
> 证据约定：[事实] 确定性提取 · [判断] 有 file:line 或文档锚点 · [未获得] 当前未采集

## 导读

> **是什么**：Automatic SQL injection and database takeover tool
> **架构一句话**：[判断] 顶层以 `data`、`lib`、`tests` 为主，入口为 `extra/esperanto/__main__.py`（静态结构判断，未做动态跟踪）。
> **最大风险**：Top1 贡献者占比 81.09%，决策集中度需关注
> **不适合**：需要稳定 API/长期支持承诺的场景，请先核对发布节奏与维护状态；依赖链许可证与权重许可能力当前未采集，不能据此做出商用结论。

## 1. 项目定位与目标

[事实] sqlmapproject/sqlmap 属于 `未指定` 领域、`classic` 通道，主语言 Python（99%），39,272 stars / 6,487 forks。

[事实] 项目自述：Automatic SQL injection and database takeover tool。

[事实] README 摘要：A DBMS-agnostic blind-extraction engine that speaks one "esperanto" at any SQL back-end, driven by nothing but a boolean oracle. Ordinary blind SQL injection retrieval needs to know the back-end first: sqlmap fingerprints the DBMS, loads that dialect's `queries.xml` row, and extracts with it. When the DBMS cannot be identified - an unknown or heavily-firewalled target, an exotic engine, a fork that answers unlike its parent - that pipeline dead-ends.。

- **目标用户**：[判断] 应用与平台开发者；终端用户与性能调优人员
- **替代方案与差异**：[未获得] 本次未采集竞品对比与 roadmap，不得据此推断「没有替代品」。
- **不解决什么**：[未获得] 没有路线图与 issue 语料，无法可靠界定能力边界。

[判断] 阶段信号：仓库已存在 5,289 天，近一年发布 1 个版本，最近提交距今 2 天，维护状态「active」。这只说明是否仍在维护，不等于成熟度结论。

## 2. 架构全景

### 2.1 上下文边界

[判断] 架构说明文档：`README.md`, `doc/translations/README-ar-AR.md`, `doc/translations/README-bg-BG.md`, `doc/translations/README-bn-BD.md`, `doc/translations/README-ckb-KU.md`；边界结论来自文档与目录结构，未经运行验证。
[事实] 硬件/内核线索：vendors=[]、kernel_langs=[]。

### 2.2 模块职责

| 模块 | 文件数 | 职责（启发式） |
|---|---:|---|
| `data` | 107 | 业务实现（职责需人工确认） |
| `lib` | 150 | 业务实现（职责需人工确认） |
| `tests` | 125 | 测试与用例 |
| `thirdparty` | 70 | 业务实现（职责需人工确认） |
| `extra` | 79 | 业务实现（职责需人工确认） |

### 2.3 一次调用的路径（运行时视图）

[判断] 静态推断：`extra/esperanto/__main__.py` → 输出。内部 import 边约 0 条，只用于判断调用方向；**未做运行时跟踪**，参数与分支需读源码确认。

### 2.4 数据与控制流

[未获得] 未检测到并行/缓存轴证据；不代表项目中不存在。

```mermaid
graph TD
  A[无可提取的内部模块依赖边]
```

## 3. 核心抽象与契约

[未获得] 本次源码切片未识别到显式接口/注册模式；这不等于项目没有抽象层，只说明当前采集粒度不足。

入口候选（可作为契约阅读起点）：`extra/esperanto/__main__.py`

## 4. 关键设计决策（ADR）

每条固定六字段：决策 / 替代 / 代价 / 证据 / 可复用规则 / 边界·反模式。

### ADR-1 · t1: 用能力阶梯探测方言，首个通过语义校验的形式胜出

- **决策**：用能力阶梯探测方言，首个通过语义校验的形式胜出
- **替代**：先指纹识别 DBMS 再加载对应方言
- **代价**：每类原语需多轮探测请求，吞吐受限
- **证据**：`extra/esperanto/README.md:44`
- **可复用规则**：未知后端时用候选形式阶梯+语义校验替代先指纹后加载
- **边界/反模式**：已知后端或需高吞吐时，直接走原生方言路径更优

### ADR-2 · t2: oracle 采用严格三态，不可观测即视为未决

- **决策**：oracle 采用严格三态，不可观测即视为未决
- **替代**：把探测失败一律当作 False
- **代价**：调用方必须显式抛出或返回非布尔值
- **证据**：`extra/esperanto/README.md:78`
- **可复用规则**：不可观测的探测不得折叠为否定结论，须保留未决态
- **边界/反模式**：oracle 可靠且无噪声时可简化为二值接口

### ADR-3 · t3: 每个恢复值附带 Integrity 分类并 fail-closed

- **决策**：每个恢复值附带 Integrity 分类并 fail-closed
- **替代**：直接返回字符串，不区分精确与近似
- **代价**：接口与调用方需处理多种完整性状态
- **证据**：`extra/esperanto/README.md:92`
- **可复用规则**：数据恢复结果须显式标注可信度，无法证明即降级
- **边界/反模式**：内部可信数据源或仅需尽力而为的场景可省略

### ADR-4 · t4: 引擎自包含不导入 sqlmap，适配层延迟导入

- **决策**：引擎自包含不导入 sqlmap，适配层延迟导入
- **替代**：直接复用 sqlmap 内部模块
- **代价**：需维护独立实现与适配代码
- **证据**：`extra/esperanto/README.md:82`
- **可复用规则**：核心引擎保持零依赖，宿主集成放在延迟导入的适配层
- **边界/反模式**：仅服务单一宿主且无独立运行需求时不必拆分

### ADR-5 · t5: 把已发现方言冻结为纯 render_* 策略对象

- **决策**：把已发现方言冻结为纯 render_* 策略对象
- **替代**：提取循环内直接拼接 SQL 并调用 oracle
- **代价**：冻结字段集不全，部分模式尚未覆盖
- **证据**：`extra/esperanto/README.md:84`
- **可复用规则**：将探测结果固化为无副作用策略，便于宿主复用与测试
- **边界/反模式**：策略字段未覆盖全部语义时，宿主循环会缺失能力

### ADR-6 · t6: 以布尔 oracle 逐字符提取，接受约一比特每请求

- **决策**：以布尔 oracle 逐字符提取，接受约一比特每请求
- **替代**：依赖指纹后批量查询或 UNION 回显
- **代价**：受网络延迟限制，速度远低于原生检索
- **证据**：`extra/esperanto/README.md:108`
- **可复用规则**：信息论受限的通道只求可达性，不追求吞吐
- **边界/反模式**：目标可指纹识别或存在回显通道时不应使用

## 5. 扩展与改造路径

[未获得] 未识别到显式插件/注册点。

[判断] 新增能力的静态路径（需按实际代码复核）：

1. 在入口处接入参数/配置（入口候选：`extra/esperanto/__main__.py`）；
2. 复用上表中的注册/分派结构，实现新的后端或适配器；
3. 补对应测试与文档，再走发布流程。

- 扩展文档：[未获得]
- 改造成本：[未获得] 需要先确认契约稳定性与测试覆盖，本报告不估算人日。

## 6. 经验卡

### 经验 1 · 未知后端时用候选形式阶梯+语义校验替代先指纹后加载

- **证据**：`extra/esperanto/README.md:44`（来自 sqlmapproject/sqlmap）
- **适用边界**：已知后端或需高吞吐时，直接走原生方言路径更优
- **反模式**：在边界之外照搬「用能力阶梯探测方言，首个通过语义校验的形式胜出」，代价会变成「每类原语需多轮探测请求，吞吐受限」
- **如果我来做**：先确认边界成立，再选择「用能力阶梯探测方言，首个通过语义校验的形式胜出」而非「先指纹识别 DBMS 再加载对应方言」

### 经验 2 · 不可观测的探测不得折叠为否定结论，须保留未决态

- **证据**：`extra/esperanto/README.md:78`（来自 sqlmapproject/sqlmap）
- **适用边界**：oracle 可靠且无噪声时可简化为二值接口
- **反模式**：在边界之外照搬「oracle 采用严格三态，不可观测即视为未决」，代价会变成「调用方必须显式抛出或返回非布尔值」
- **如果我来做**：先确认边界成立，再选择「oracle 采用严格三态，不可观测即视为未决」而非「把探测失败一律当作 False」

### 经验 3 · 数据恢复结果须显式标注可信度，无法证明即降级

- **证据**：`extra/esperanto/README.md:92`（来自 sqlmapproject/sqlmap）
- **适用边界**：内部可信数据源或仅需尽力而为的场景可省略
- **反模式**：在边界之外照搬「每个恢复值附带 Integrity 分类并 fail-closed」，代价会变成「接口与调用方需处理多种完整性状态」
- **如果我来做**：先确认边界成立，再选择「每个恢复值附带 Integrity 分类并 fail-closed」而非「直接返回字符串，不区分精确与近似」

### 经验 4 · 核心引擎保持零依赖，宿主集成放在延迟导入的适配层

- **证据**：`extra/esperanto/README.md:82`（来自 sqlmapproject/sqlmap）
- **适用边界**：仅服务单一宿主且无独立运行需求时不必拆分
- **反模式**：在边界之外照搬「引擎自包含不导入 sqlmap，适配层延迟导入」，代价会变成「需维护独立实现与适配代码」
- **如果我来做**：先确认边界成立，再选择「引擎自包含不导入 sqlmap，适配层延迟导入」而非「直接复用 sqlmap 内部模块」

### 经验 5 · 将探测结果固化为无副作用策略，便于宿主复用与测试

- **证据**：`extra/esperanto/README.md:84`（来自 sqlmapproject/sqlmap）
- **适用边界**：策略字段未覆盖全部语义时，宿主循环会缺失能力
- **反模式**：在边界之外照搬「把已发现方言冻结为纯 render_* 策略对象」，代价会变成「冻结字段集不全，部分模式尚未覆盖」
- **如果我来做**：先确认边界成立，再选择「把已发现方言冻结为纯 render_* 策略对象」而非「提取循环内直接拼接 SQL 并调用 oracle」

## 附录 A 证据索引与未知项

### A1. 代码证据索引

| id | 决策 | 证据 |
|---|---|---|
| t1 | 用能力阶梯探测方言，首个通过语义校验的形式胜出 | `extra/esperanto/README.md:44` |
| t2 | oracle 采用严格三态，不可观测即视为未决 | `extra/esperanto/README.md:78` |
| t3 | 每个恢复值附带 Integrity 分类并 fail-closed | `extra/esperanto/README.md:92` |
| t4 | 引擎自包含不导入 sqlmap，适配层延迟导入 | `extra/esperanto/README.md:82` |
| t5 | 把已发现方言冻结为纯 render_* 策略对象 | `extra/esperanto/README.md:84` |
| t6 | 以布尔 oracle 逐字符提取，接受约一比特每请求 | `extra/esperanto/README.md:108` |
| t7 | 目录枚举用 keyset 分页，不依赖方言行数限制 | `extra/esperanto/README.md:60` |

- 置信度：med
- 架构范式标签：广适配、模块化

### A2. 外部资料

- 来源：deepwiki
- url：https://deepwiki.com/sqlmapproject/sqlmap
- fetched_at：2026-12-19T15:47:28Z
- sha256：`07f0aefc67cd403979ee081b48bd683dabb7ba1da694545f9f2ffc5146961f6f`
- 判定：hit — 正文含 8 个仓库内真实路径（阈值 3）
- 原文快照：`source.txt`（与判定元数据分文件存放）

### A3. 未获得项

- 依赖链许可证、模型权重/数据许可、CLA —— 未采集；
- issue/PR 响应质量、CI 运行结果 —— 未采集；
- roadmap、竞品对比、用户画像 —— 未采集；
**未获得的指标**：

- `used_by`：GitHub 无公开 API；L0 标注为未获得，不估算


## 附录 B 许可证 / 维护 / 工程 / 成本

### B1. 许可证与合规风险

[事实] 主许可证 **NOASSERTION**；组织类型 —；治理文档：未检出。

[未获得] 依赖链是否存在 GPL/AGPL、模型权重与数据集许可、CLA 要求；这些必须人工或由后续数据源补齐，本报告不给出「可商用」结论。

### B2. 维护状态与风险

[事实] 贡献者 149 人，Top1 占比 81.09%；近 90 天 / 365 天提交 201 / 941 次；最近提交距今 2 天，维护状态「active」。

- Top1 贡献者占比 81.09%，决策集中度需关注
- 未检出治理文档，贡献与决策流程可能不透明

### B3. 运行与工程体系

[事实] 仓库约 898 个文件、14.6 MiB；本次采集 20 个源码切片（tarball `222cb5b37377c18b`）。
[事实] 语言构成：C 0.22%、C++ 0.03%、Dockerfile 0.00%、PLSQL 0.01%、PLpgSQL 0.01%、Perl 0.04%、Python 99.45%、Shell 0.24%、TSQL 0.01%；硬件 vendors=[]、kernel_langs=[]。

[未获得] 构建脚本、依赖安装、测试体系、CI/CD、配置与 secret 管理未采集；本报告不能回答「能否在目标环境跑起来」。

**特征卡已知限制**：

- 证据来自 20 个源码切片的逐行扫描，未覆盖文件不计入
- issue_close_ratio_90d 需 search API，L0/L1 未调用
- cncf_or_foundation 与 Organization 的 org_type 细分需人工判定，置 null

### B4. 运行元数据与成本

| 项 | 值 |
|---|---|
| 仓库 | sqlmapproject/sqlmap |
| commit | `b505561c40697f672be6354c70977758f86c8474` |
| 分析基准时间 (as-of) | 2026-12-19T09:17:43Z |
| 通道 / 领域 | classic / 未指定 |
| 请求档位 (requested_depth) | fast |
| **实际档位** (actual_depth) | fast |
| 降级原因 (reason) | baseline — 按通道基线 |
| 配额状态 (quota_state) | strong 0/1、fast 4/5（周起点 2026-12-14）；tokens 周 44280/2000000、月 153590/6000000（月起点 2026-12-01） |
| 快照 sha256 | `de38acfbc7b625d41ef8b2e0b4f1b0143df6668b7cf929f5dc48e62b0398fae2` |
| 成本说明 | 本次 ¥0.0203（模型调用 1 次）；输入 7,699 tok / 命中 256 tok / 输出 681 tok |
| 累计 | 本周 ¥0.1209 / 52,660 tok；本月 ¥0.3667 / 161,970 tok |
| 单价 | deepseek-flash 输入未命中 ¥2/M · 缓存命中 ¥0.04/M · 输出 ¥8/M（官方中文页，核对 2026-11-03，取高峰价；低谷约为一半） |
| 口径 | 本次分析的成本（不含开发期重复调用）；账户累计见 cost；成本说明同 as-of 重跑不变（幂等优先）；两者不一致是设计，不是 bug |

**档位决策链路**：

1. L1 通道基线：classic → strong；自动链按 auto_default=fast 取更省档位 → fast（非 L4 人工 override）
2. 凭据：齐全
3. L2 周配额：fast 已用 4/5，未用满
4. L3 预算：估算 3559 × 安全系数 1.3 = 4626 tok（单选上限 120000），周 44280/2000000
5. 结论：实际档位 fast（按通道基线）

**上下文组装**（裁剪发生在调用之前）：

| 块 | 优先级 | 估算 token |
|---|---|---|
| featcard | 1 | 1,556 |
| readme | 2 | 2,003 |

- 丢弃：—
- 合计 3,559 / 上限 120,000

### B5. 特征卡摘要

- 卡文件：`data/featcards/sqlmapproject__sqlmap__b505561c40697f672be6354c70977758f86c8474.json`（schema 1.0）
- 入口文件：extra/esperanto/__main__.py
- 最大目录深度：7；monorepo：否
- 源码切片：20 个文件（tarball `222cb5b37377c18b`）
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
| Star / Fork | 39,272 / 6,487 |
| 被依赖 (Used by) | — |
| 贡献者 / Top1 占比 | 149 / 81.09% |
| Top10 贡献集中度 | 98.56% |
| 90 天 / 365 天提交 | 201 / 941 |
| 最近提交 / 距今天数 | 2026-12-17T13:25:57Z / 2 |
| 维护状态 | active |
| 项目年龄 / 发布数(365d) | 5,289 天 / 1 |
| 组织类型 / 许可证 | — / NOASSERTION |
| 文件数 / 体积 | 898 / 14.6 MiB |
| 内部模块依赖边 | 0 |

**语言构成**：C 0.22%、C++ 0.03%、Dockerfile 0.00%、PLSQL 0.01%、PLpgSQL 0.01%、Perl 0.04%、Python 99.45%、Shell 0.24%、TSQL 0.01%

**模块体量 Top10**

| 模块 | 文件数 | 字节 |
|---|---|---|
| data | 107 | 7,205,224 |
| lib | 150 | 2,850,238 |
| tests | 125 | 1,730,000 |
| thirdparty | 70 | 1,589,491 |
| extra | 79 | 768,507 |
| plugins | 237 | 650,886 |
| doc | 31 | 206,386 |
| tamper | 85 | 144,546 |
| . | 8 | 117,709 |
| .github | 6 | 10,767 |

**未获得的指标**：

- `used_by`：GitHub 无公开 API；L0 标注为未获得，不估算
