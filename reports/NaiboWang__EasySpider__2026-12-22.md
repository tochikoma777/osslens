# NaiboWang/EasySpider 深度分析

> 阅读档位：选型尽调（profile=adoption_due_diligence）
> 注意力预算：定位 15 / 架构 15 / 抽象 10 / ADR 10 / 扩展 5 / 经验卡 0 / 工程维护 45
> 证据约定：[事实] 确定性提取 · [判断] 有 file:line 或文档锚点 · [未获得] 当前未采集

## 导读

> **是什么**：A visual no-code/code-free web crawler/spider易采集：一个可视化浏览器自动化测试/数据采集/网页爬虫软件，可以无代码图形化的设计和执行爬虫任务。别名：ServiceWrapper面向Web应用的智能化服务封装系统。
> **架构一句话**：[判断] 顶层以 `media`、`ElectronJS`、`.temp_to_pub` 为主，入口为 `ElectronJS/src/index.js`（静态结构判断，未做动态跟踪）。
> **最大风险**：Top1 贡献者占比 65.74%，决策集中度需关注
> **不适合**：需要稳定 API/长期支持承诺的场景，请先核对发布节奏与维护状态；依赖链许可证与权重许可能力当前未采集，不能据此做出商用结论。

## 1. 项目定位与目标

[事实] NaiboWang/EasySpider 属于 `未指定` 领域、`classic` 通道，主语言 JavaScript（64%），44,856 stars / 5,392 forks。

[事实] 项目自述：A visual no-code/code-free web crawler/spider易采集：一个可视化浏览器自动化测试/数据采集/网页爬虫软件，可以无代码图形化的设计和执行爬虫任务。别名：ServiceWrapper面向Web应用的智能化服务封装系统。。

[事实] README 摘要：一个**完全免费**（**包括商业使用和二次开发**）的可视化浏览器自动化测试/数据采集/爬虫软件，可以使用图形化界面，无代码可视化的设计和执行任务。只需要在网页上选择自己想要操作的内容并根据提示框操作即可完成任务的设计和执行。同时软件还可以单独以命令行的方式进行执行，从而可以很方便的嵌入到其他系统中。 A **completely free (including for commercial use and secondary development)** visual browser automation test/data collection/crawler software, which can be used to design and execute tasks in a code-free visual way. You only need to select the content you want to operate on the web page and follow the prompts to complete the design and execution of the task. At the same time, the software can also be executed separately in the command line, s。

- **目标用户**：[未获得] 现有材料不足以判断目标用户
- **替代方案与差异**：[未获得] 本次未采集竞品对比与 roadmap，不得据此推断「没有替代品」。
- **不解决什么**：[未获得] 没有路线图与 issue 语料，无法可靠界定能力边界。

[判断] 阶段信号：仓库已存在 2,348 天，近一年发布 1 个版本，最近提交距今 1 天，维护状态「active」。这只说明是否仍在维护，不等于成熟度结论。

## 2. 架构全景

### 2.1 上下文边界

[判断] 架构说明文档：`.temp_to_pub/EasySpider_Linux_x64/readme.txt`, `.temp_to_pub/EasySpider_MacOS/readme.txt`, `.temp_to_pub/EasySpider_windows_x32/readme.txt`, `.temp_to_pub/EasySpider_windows_x64/Readme.txt`, `.temp_to_pub/Readme.md`；边界结论来自文档与目录结构，未经运行验证。
[事实] 硬件/内核线索：vendors=[]、kernel_langs=[]。

### 2.2 模块职责

| 模块 | 文件数 | 职责（启发式） |
|---|---:|---|
| `media` | 49 | 业务实现（职责需人工确认） |
| `ElectronJS` | 492 | 业务实现（职责需人工确认） |
| `.temp_to_pub` | 1,122 | 业务实现（职责需人工确认） |
| `Docs` | 1 | 文档 |
| `Extension` | 27 | 业务实现（职责需人工确认） |

### 2.3 一次调用的路径（运行时视图）

[判断] 静态推断：`ElectronJS/src/index.js`, `ElectronJS/src/taskGrid/element-ui/index.js`, `Examples/Sample Tasks with Python/main.py` → 输出。内部 import 边约 0 条，只用于判断调用方向；**未做运行时跟踪**，参数与分支需读源码确认。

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
| `plugin` | `.temp_to_pub/EasySpider_Linux_x64/Code/easyspider_executestage.py:2379` | 候选扩展/契约点 |
| `plugin` | `.temp_to_pub/EasySpider_windows_x64/Code/easyspider_executestage.py:2379` | 候选扩展/契约点 |
| `plugin` | `ExecuteStage/easyspider_executestage.py:2592` | 候选扩展/契约点 |

[判断] 这些命中说明项目存在注册/适配/分派结构，但**未做 AST 分析**，无法确认继承关系与调用契约的完整性。

入口候选（可作为契约阅读起点）：`ElectronJS/src/index.js`、`ElectronJS/src/taskGrid/element-ui/index.js`、`Examples/Sample Tasks with Python/main.py`

## 4. 关键设计决策（ADR）

每条固定六字段：决策 / 替代 / 代价 / 证据 / 可复用规则 / 边界·反模式。

### ADR-1 · t1: 可选依赖缺失时降级并提示完整版执行器

- **决策**：可选依赖缺失时降级并提示完整版执行器
- **替代**：强制安装 ddddocr/pandas 否则启动失败
- **代价**：功能静默降级，用户需另装完整版
- **证据**：`ExecuteStage/easyspider_executestage.py:47`
- **可复用规则**：重依赖用 try/except 可选导入，缺失时降级并提示替代方案
- **边界/反模式**：核心路径依赖该库时不可降级，应直接失败

### ADR-2 · t2: pageLoadStrategy 设为 none 不等待整页加载

- **决策**：pageLoadStrategy 设为 none 不等待整页加载
- **替代**：默认 normal 等待页面完全加载
- **代价**：需自行轮询元素，易出现时序竞态
- **证据**：`ExecuteStage/easyspider_executestage.py:70`
- **可复用规则**：爬虫场景用 none 加载策略换取速度，配合显式等待
- **边界/反模式**：依赖完整 DOM 或懒加载资源的页面不适用

### ADR-3 · t3: 用环境变量与平台分支解析数据目录并 chdir

- **决策**：用环境变量与平台分支解析数据目录并 chdir
- **替代**：依赖当前工作目录的相对路径
- **代价**：全局 chdir 影响进程内其他路径逻辑
- **证据**：`ExecuteStage/easyspider_executestage.py:78`
- **可复用规则**：打包应用用环境变量注入可变数据目录，避免依赖 cwd
- **边界/反模式**：多线程共享 cwd 或库内部依赖 cwd 时慎用

### ADR-4 · t4: macOS 上跳过 undetected_chromedriver 导入

- **决策**：macOS 上跳过 undetected_chromedriver 导入
- **替代**：全平台统一使用反检测驱动
- **代价**：macOS 反爬能力弱于其他平台
- **证据**：`ExecuteStage/easyspider_executestage.py:66`
- **可复用规则**：平台不兼容的增强组件按平台条件导入，保证主流程可用
- **边界/反模式**：反检测是核心需求且平台必须支持时不可跳过

### ADR-5 · t5: 用 IntEnum 枚举统一操作与写入模式

- **决策**：用 IntEnum 枚举统一操作与写入模式
- **替代**：散落的字符串常量或魔法数字
- **代价**：新增模式需同步修改枚举与分支
- **证据**：`ExecuteStage/constants.py:5`
- **可复用规则**：跨模块共享的有限状态用枚举集中定义，避免魔法值
- **边界/反模式**：模式频繁动态扩展或需外部配置驱动时枚举不适用

### ADR-6 · t6: 任务步骤持久化到 steps.txt 支持断点续跑

- **决策**：任务步骤持久化到 steps.txt 支持断点续跑
- **替代**：每次从头执行任务
- **代价**：需维护步骤文件与恢复状态一致性
- **证据**：`.temp_to_pub/EasySpider_Linux_x64/Code/easyspider_executestage.py:118`
- **可复用规则**：长任务把进度落盘，支持中断后从断点恢复
- **边界/反模式**：短任务或幂等成本低时持久化是额外负担

## 5. 扩展与改造路径

[事实] 可扩展点候选（与第 3 章同源，已排除测试目录）：

- `.temp_to_pub/EasySpider_Linux_x64/Code/easyspider_executestage.py:2379` → plugin
- `.temp_to_pub/EasySpider_windows_x64/Code/easyspider_executestage.py:2379` → plugin
- `ExecuteStage/easyspider_executestage.py:2592` → plugin

[判断] 新增能力的静态路径（需按实际代码复核）：

1. 在入口处接入参数/配置（入口候选：`ElectronJS/src/index.js`, `ElectronJS/src/taskGrid/element-ui/index.js`, `Examples/Sample Tasks with Python/main.py`）；
2. 复用上表中的注册/分派结构，实现新的后端或适配器；
3. 补对应测试与文档，再走发布流程。

- 扩展文档：[未获得]
- 改造成本：[未获得] 需要先确认契约稳定性与测试覆盖，本报告不估算人日。

## 6. 经验卡

### 经验 1 · 重依赖用 try/except 可选导入，缺失时降级并提示替代方案

- **证据**：`ExecuteStage/easyspider_executestage.py:47`（来自 NaiboWang/EasySpider）
- **适用边界**：核心路径依赖该库时不可降级，应直接失败
- **反模式**：在边界之外照搬「可选依赖缺失时降级并提示完整版执行器」，代价会变成「功能静默降级，用户需另装完整版」
- **如果我来做**：先确认边界成立，再选择「可选依赖缺失时降级并提示完整版执行器」而非「强制安装 ddddocr/pandas 否则启动失败」

### 经验 2 · 爬虫场景用 none 加载策略换取速度，配合显式等待

- **证据**：`ExecuteStage/easyspider_executestage.py:70`（来自 NaiboWang/EasySpider）
- **适用边界**：依赖完整 DOM 或懒加载资源的页面不适用
- **反模式**：在边界之外照搬「pageLoadStrategy 设为 none 不等待整页加载」，代价会变成「需自行轮询元素，易出现时序竞态」
- **如果我来做**：先确认边界成立，再选择「pageLoadStrategy 设为 none 不等待整页加载」而非「默认 normal 等待页面完全加载」

### 经验 3 · 打包应用用环境变量注入可变数据目录，避免依赖 cwd

- **证据**：`ExecuteStage/easyspider_executestage.py:78`（来自 NaiboWang/EasySpider）
- **适用边界**：多线程共享 cwd 或库内部依赖 cwd 时慎用
- **反模式**：在边界之外照搬「用环境变量与平台分支解析数据目录并 chdir」，代价会变成「全局 chdir 影响进程内其他路径逻辑」
- **如果我来做**：先确认边界成立，再选择「用环境变量与平台分支解析数据目录并 chdir」而非「依赖当前工作目录的相对路径」

### 经验 4 · 平台不兼容的增强组件按平台条件导入，保证主流程可用

- **证据**：`ExecuteStage/easyspider_executestage.py:66`（来自 NaiboWang/EasySpider）
- **适用边界**：反检测是核心需求且平台必须支持时不可跳过
- **反模式**：在边界之外照搬「macOS 上跳过 undetected_chromedriver 导入」，代价会变成「macOS 反爬能力弱于其他平台」
- **如果我来做**：先确认边界成立，再选择「macOS 上跳过 undetected_chromedriver 导入」而非「全平台统一使用反检测驱动」

### 经验 5 · 跨模块共享的有限状态用枚举集中定义，避免魔法值

- **证据**：`ExecuteStage/constants.py:5`（来自 NaiboWang/EasySpider）
- **适用边界**：模式频繁动态扩展或需外部配置驱动时枚举不适用
- **反模式**：在边界之外照搬「用 IntEnum 枚举统一操作与写入模式」，代价会变成「新增模式需同步修改枚举与分支」
- **如果我来做**：先确认边界成立，再选择「用 IntEnum 枚举统一操作与写入模式」而非「散落的字符串常量或魔法数字」

## 附录 A 证据索引与未知项

### A1. 代码证据索引

| id | 决策 | 证据 |
|---|---|---|
| t1 | 可选依赖缺失时降级并提示完整版执行器 | `ExecuteStage/easyspider_executestage.py:47` |
| t2 | pageLoadStrategy 设为 none 不等待整页加载 | `ExecuteStage/easyspider_executestage.py:70` |
| t3 | 用环境变量与平台分支解析数据目录并 chdir | `ExecuteStage/easyspider_executestage.py:78` |
| t4 | macOS 上跳过 undetected_chromedriver 导入 | `ExecuteStage/easyspider_executestage.py:66` |
| t5 | 用 IntEnum 枚举统一操作与写入模式 | `ExecuteStage/constants.py:5` |
| t6 | 任务步骤持久化到 steps.txt 支持断点续跑 | `.temp_to_pub/EasySpider_Linux_x64/Code/easyspider_executestage.py:118` |
| t7 | 启动时 freeze_support 防止多开死循环 | `ExecuteStage/easyspider_executestage.py:44` |

- 置信度：med
- 架构范式标签：广适配、模块化
- 模式 `plugin`：`.temp_to_pub/EasySpider_Linux_x64/Code/easyspider_executestage.py:2379`
- 模式 `plugin`：`.temp_to_pub/EasySpider_windows_x64/Code/easyspider_executestage.py:2379`
- 模式 `plugin`：`ExecuteStage/easyspider_executestage.py:2592`

### A2. 外部资料

- 来源：deepwiki
- url：https://deepwiki.com/NaiboWang/EasySpider
- fetched_at：2026-12-22T17:55:29Z
- sha256：`1b8262210ef44999ec388ee21d381559b45cf96a511ee7dfb3096316bf5893fb`
- 判定：hit — 正文含 13 个仓库内真实路径（阈值 3）
- 原文快照：`source.txt`（与判定元数据分文件存放）

### A3. 未获得项

- 依赖链许可证、模型权重/数据许可、CLA —— 未采集；
- issue/PR 响应质量、CI 运行结果 —— 未采集；
- roadmap、竞品对比、用户画像 —— 未采集；
**未获得的指标**：

- `used_by`：GitHub 无公开 API；L0 标注为未获得，不估算


## 附录 B 许可证 / 维护 / 工程 / 成本

### B1. 许可证与合规风险

[事实] 主许可证 **AGPL-3.0**；组织类型 personal；治理文档：未检出。

[未获得] 依赖链是否存在 GPL/AGPL、模型权重与数据集许可、CLA 要求；这些必须人工或由后续数据源补齐，本报告不给出「可商用」结论。

### B2. 维护状态与风险

[事实] 贡献者 16 人，Top1 占比 65.74%；近 90 天 / 365 天提交 32 / 77 次；最近提交距今 1 天，维护状态「active」。

- Top1 贡献者占比 65.74%，决策集中度需关注
- 未检出治理文档，贡献与决策流程可能不透明

### B3. 运行与工程体系

[事实] 仓库约 1,758 个文件、95.2 MiB；本次采集 19 个源码切片（tarball `dbea03518f724787`）。
[事实] 语言构成：Batchfile 0.20%、CSS 7.74%、HTML 8.42%、JavaScript 63.91%、Python 18.12%、Shell 0.35%、TypeScript 0.08%、Vue 1.20%；硬件 vendors=[]、kernel_langs=[]。

[未获得] 构建脚本、依赖安装、测试体系、CI/CD、配置与 secret 管理未采集；本报告不能回答「能否在目标环境跑起来」。

**特征卡已知限制**：

- 证据来自 19 个源码切片的逐行扫描，未覆盖文件不计入
- issue_close_ratio_90d 需 search API，L0/L1 未调用
- cncf_or_foundation 与 Organization 的 org_type 细分需人工判定，置 null

### B4. 运行元数据与成本

| 项 | 值 |
|---|---|
| 仓库 | NaiboWang/EasySpider |
| commit | `da3a60a350b5b09153df3ea0bce2d71e70157732` |
| 分析基准时间 (as-of) | 2026-12-22T10:19:09Z |
| 通道 / 领域 | classic / 未指定 |
| 请求档位 (requested_depth) | fast |
| **实际档位** (actual_depth) | fast |
| 降级原因 (reason) | baseline — 按通道基线 |
| 配额状态 (quota_state) | strong 0/1、fast 1/5（周起点 2026-12-21）；tokens 周 7802/2000000、月 169772/6000000（月起点 2026-12-01） |
| 快照 sha256 | `df621f3574879e0fc045cd17abb7fa3f39a73e294f5003767c44905832911cc5` |
| 成本说明 | 本次 ¥0.0380（模型调用 1 次）；输入 16,486 tok / 命中 256 tok / 输出 692 tok |
| 累计 | 本周 ¥0.0553 / 24,980 tok；本月 ¥0.4220 / 186,950 tok |
| 单价 | deepseek-flash 输入未命中 ¥2/M · 缓存命中 ¥0.04/M · 输出 ¥8/M（官方中文页，核对 2026-11-03，取高峰价；低谷约为一半） |
| 口径 | 本次分析的成本（不含开发期重复调用）；账户累计见 cost；成本说明同 as-of 重跑不变（幂等优先）；两者不一致是设计，不是 bug |

**档位决策链路**：

1. L1 通道基线：classic → strong；自动链按 auto_default=fast 取更省档位 → fast（非 L4 人工 override）
2. 凭据：齐全
3. L2 周配额：fast 已用 1/5，未用满
4. L3 预算：估算 10608 × 安全系数 1.3 = 13790 tok（单选上限 120000），周 7802/2000000
5. 结论：实际档位 fast（按通道基线）

**上下文组装**（裁剪发生在调用之前）：

| 块 | 优先级 | 估算 token |
|---|---|---|
| featcard | 1 | 1,568 |
| readme | 2 | 4,276 |
| source_files:.github/FUNDING.yml | 4 | 12 |
| source_files:.temp_to_pub/EasySpider_Linux_x64/Code/easyspider_executestage.py | 4 | 1,519 |
| source_files:.temp_to_pub/EasySpider_windows_x64/Code/easyspider_executestage.py | 4 | 1,520 |
| source_files:Examples/Sample Tasks with Python/main.py | 4 | 41 |
| source_files:ExecuteStage/constants.py | 4 | 159 |
| source_files:ExecuteStage/easyspider_executestage.py | 4 | 1,513 |

- 丢弃：—
- 合计 10,608 / 上限 120,000

### B5. 特征卡摘要

- 卡文件：`data/featcards/NaiboWang__EasySpider__da3a60a350b5b09153df3ea0bce2d71e70157732.json`（schema 1.0）
- 入口文件：ElectronJS/src/index.js, ElectronJS/src/taskGrid/element-ui/index.js, Examples/Sample Tasks with Python/main.py
- 最大目录深度：6；monorepo：是
- 源码切片：19 个文件（tarball `dbea03518f724787`）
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

- 证据来自 19 个源码切片的逐行扫描，未覆盖文件不计入
- issue_close_ratio_90d 需 search API，L0/L1 未调用
- cncf_or_foundation 与 Organization 的 org_type 细分需人工判定，置 null

### B6. 体检事实（确定性，零 LLM）

| 指标 | 值 |
|---|---|
| Star / Fork | 44,856 / 5,392 |
| 被依赖 (Used by) | — |
| 贡献者 / Top1 占比 | 16 / 65.74% |
| Top10 贡献集中度 | 97.61% |
| 90 天 / 365 天提交 | 32 / 77 |
| 最近提交 / 距今天数 | 2026-12-21T16:38:58Z / 1 |
| 维护状态 | active |
| 项目年龄 / 发布数(365d) | 2,348 天 / 1 |
| 组织类型 / 许可证 | personal / AGPL-3.0 |
| 文件数 / 体积 | 1,758 / 95.2 MiB |
| 内部模块依赖边 | 0 |

**语言构成**：Batchfile 0.20%、CSS 7.74%、HTML 8.42%、JavaScript 63.91%、Python 18.12%、Shell 0.35%、TypeScript 0.08%、Vue 1.20%

**模块体量 Top10**

| 模块 | 文件数 | 字节 |
|---|---|---|
| media | 49 | 40,041,710 |
| ElectronJS | 492 | 29,469,519 |
| .temp_to_pub | 1,122 | 22,410,381 |
| Docs | 1 | 6,266,116 |
| Extension | 27 | 759,123 |
| ExecuteStage | 30 | 383,852 |
| Examples | 20 | 350,513 |
| . | 5 | 78,520 |
| scripts | 10 | 60,512 |
| .github | 2 | 1,192 |

**未获得的指标**：

- `used_by`：GitHub 无公开 API；L0 标注为未获得，不估算
