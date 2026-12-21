# ionic-team/ionic-framework 深度分析

> 阅读档位：选型尽调（profile=adoption_due_diligence）
> 注意力预算：定位 15 / 架构 15 / 抽象 10 / ADR 10 / 扩展 5 / 经验卡 0 / 工程维护 45
> 证据约定：[事实] 确定性提取 · [判断] 有 file:line 或文档锚点 · [未获得] 当前未采集

## 导读

> **是什么**：A powerful cross-platform UI toolkit for building native-quality iOS, Android, and Progressive Web Apps with HTML, CSS, and JavaScript.
> **架构一句话**：[判断] 顶层以 `core`、`packages`、`.` 为主，入口为 `core/custom-rules/index.js`（静态结构判断，未做动态跟踪）。
> **最大风险**：Top1 贡献者占比 17.20%，决策集中度需关注
> **不适合**：需要稳定 API/长期支持承诺的场景，请先核对发布节奏与维护状态；依赖链许可证与权重许可能力当前未采集，不能据此做出商用结论。

## 1. 项目定位与目标

[事实] ionic-team/ionic-framework 属于 `未指定` 领域、`classic` 通道，主语言 TypeScript（68%），52,829 stars / 13,291 forks。

[事实] 项目自述：A powerful cross-platform UI toolkit for building native-quality iOS, Android, and Progressive Web Apps with HTML, CSS, and JavaScript.。

[事实] README 摘要：Ionic Framework integration for Vue 3 apps. 1. Install dependencies in `@ionic/core`: cd core && npm install 2. Build `@ionic/core`. This will generate Vue component bindings in the `packages/vue` directory: npm run build 3. Install dependencies in `@ionic/vue`: cd packages/vue && npm install 4. Build `@ionic/vue`: npm run build 5. Install dependencies in `@ionic/vue-router`: cd packages/vue-router && npm install 6. Build `@ionic/vue-router`:。

- **目标用户**：[判断] 应用与平台开发者；终端用户与性能调优人员
- **替代方案与差异**：[未获得] 本次未采集竞品对比与 roadmap，不得据此推断「没有替代品」。
- **不解决什么**：[未获得] 没有路线图与 issue 语料，无法可靠界定能力边界。

[判断] 阶段信号：仓库已存在 4,871 天，近一年发布 45 个版本，最近提交距今 3 天，维护状态「active」。这只说明是否仍在维护，不等于成熟度结论。

## 2. 架构全景

### 2.1 上下文边界

[判断] 架构说明文档：`README.md`, `core/README.md`, `core/src/utils/test/playwright/docs/README.md`, `docs/README.md`, `docs/angular/README.md`；边界结论来自文档与目录结构，未经运行验证。
[事实] 硬件/内核线索：vendors=[]、kernel_langs=[]。

### 2.2 模块职责

| 模块 | 文件数 | 职责（启发式） |
|---|---:|---|
| `core` | 9,135 | 核心实现 |
| `packages` | 1,463 | 业务实现（职责需人工确认） |
| `.` | 13 | 业务实现（职责需人工确认） |
| `CHANGELOG_ARCHIVE` | 2 | 业务实现（职责需人工确认） |
| `docs` | 25 | 文档 |

### 2.3 一次调用的路径（运行时视图）

[判断] 静态推断：`core/custom-rules/index.js`, `core/src/index.ts`, `core/src/utils/browser/index.ts`, `core/src/utils/content/index.ts`, `core/src/utils/floating-point/index.ts`, `core/src/utils/focus-controller/index.ts`, `core/src/utils/forms/index.ts`, `core/src/utils/gesture/index.ts`, `core/src/utils/logging/index.ts`, `core/src/utils/menu-controller/index.ts`, `core/src/utils/rtl/index.ts`, `core/src/utils/sanitization/index.ts`, `core/src/utils/tap-click/index.ts`, `core/src/utils/test/playwright/index.ts`, `core/src/utils/test/playwright/matchers/index.ts`, `core/src/utils/test/playwright/page/utils/index.ts`, `core/src/utils/test/playwright/viewports/index.ts`, `core/src/utils/transition/index.ts`, `packages/angular/schematics/add/index.ts`, `packages/angular/src/common/directives/control-value-accessors/index.ts`, `packages/angular/src/common/index.ts`, `packages/angular/src/lazy/directives/control-value-accessors/index.ts`, `packages/angular/src/lazy/directives/validators/index.ts`, `packages/angular/src/lazy/index.ts`, `packages/angular/src/standalone/directives/index.ts`, `packages/angular/src/standalone/index.ts`, `packages/angular/test/base/src/app/lazy/keep-contents-mounted/index.ts`, `packages/angular/test/base/src/app/lazy/modal-dynamic-wrapper/index.ts`, `packages/angular/test/base/src/app/lazy/modal-inline/index.ts`, `packages/angular/test/base/src/app/lazy/modal-sheet-inline/index.ts`, `packages/angular/test/base/src/app/lazy/overlays-inline/index.ts`, `packages/angular/test/base/src/app/lazy/popover-inline/index.ts`, `packages/angular/test/base/src/app/lazy/version-test/index.ts`, `packages/migrate/src/migrations/index.ts`, `packages/react-router/src/index.ts`, `packages/react-router/test/base/src/utils/index.ts`, `packages/react-router/test/base/tests/e2e/plugins/index.js`, `packages/react-router/test/base/tests/e2e/support/index.js`, `packages/react/__mocks__/@ionic/core/loader/index.js`, `packages/react/__mocks__/ionicons/icons/index.js`, `packages/react/__mocks__/ionicons/index.js`, `packages/react/src/components/index.ts`, `packages/react/src/components/react-component-lib/index.ts`, `packages/react/src/index.ts`, `packages/react/src/lifecycle/index.ts`, `packages/react/src/models/index.ts`, `packages/react/src/routing/index.ts`, `packages/react/test/base/tests/e2e/plugins/index.js`, `packages/react/test/base/tests/e2e/support/index.js`, `packages/vue-router/src/index.ts`, `packages/vue/src/index.ts`, `packages/vue/test/base/src/router/index.ts`, `packages/vue/test/base/tests/e2e/plugins/index.js`, `packages/vue/test/base/tests/e2e/support/index.js` → 输出。内部 import 边约 0 条，只用于判断调用方向；**未做运行时跟踪**，参数与分支需读源码确认。

### 2.4 数据与控制流

[未获得] 未检测到并行/缓存轴证据；不代表项目中不存在。

```mermaid
graph TD
  A[无可提取的内部模块依赖边]
```

## 3. 核心抽象与契约

[未获得] 本次源码切片未识别到显式接口/注册模式；这不等于项目没有抽象层，只说明当前采集粒度不足。

入口候选（可作为契约阅读起点）：`core/custom-rules/index.js`、`core/src/index.ts`、`core/src/utils/browser/index.ts`、`core/src/utils/content/index.ts`、`core/src/utils/floating-point/index.ts`、`core/src/utils/focus-controller/index.ts`、`core/src/utils/forms/index.ts`、`core/src/utils/gesture/index.ts`、`core/src/utils/logging/index.ts`、`core/src/utils/menu-controller/index.ts`、`core/src/utils/rtl/index.ts`、`core/src/utils/sanitization/index.ts`、`core/src/utils/tap-click/index.ts`、`core/src/utils/test/playwright/index.ts`、`core/src/utils/test/playwright/matchers/index.ts`、`core/src/utils/test/playwright/page/utils/index.ts`、`core/src/utils/test/playwright/viewports/index.ts`、`core/src/utils/transition/index.ts`、`packages/angular/schematics/add/index.ts`、`packages/angular/src/common/directives/control-value-accessors/index.ts`、`packages/angular/src/common/index.ts`、`packages/angular/src/lazy/directives/control-value-accessors/index.ts`、`packages/angular/src/lazy/directives/validators/index.ts`、`packages/angular/src/lazy/index.ts`、`packages/angular/src/standalone/directives/index.ts`、`packages/angular/src/standalone/index.ts`、`packages/angular/test/base/src/app/lazy/keep-contents-mounted/index.ts`、`packages/angular/test/base/src/app/lazy/modal-dynamic-wrapper/index.ts`、`packages/angular/test/base/src/app/lazy/modal-inline/index.ts`、`packages/angular/test/base/src/app/lazy/modal-sheet-inline/index.ts`、`packages/angular/test/base/src/app/lazy/overlays-inline/index.ts`、`packages/angular/test/base/src/app/lazy/popover-inline/index.ts`、`packages/angular/test/base/src/app/lazy/version-test/index.ts`、`packages/migrate/src/migrations/index.ts`、`packages/react-router/src/index.ts`、`packages/react-router/test/base/src/utils/index.ts`、`packages/react-router/test/base/tests/e2e/plugins/index.js`、`packages/react-router/test/base/tests/e2e/support/index.js`、`packages/react/__mocks__/@ionic/core/loader/index.js`、`packages/react/__mocks__/ionicons/icons/index.js`、`packages/react/__mocks__/ionicons/index.js`、`packages/react/src/components/index.ts`、`packages/react/src/components/react-component-lib/index.ts`、`packages/react/src/index.ts`、`packages/react/src/lifecycle/index.ts`、`packages/react/src/models/index.ts`、`packages/react/src/routing/index.ts`、`packages/react/test/base/tests/e2e/plugins/index.js`、`packages/react/test/base/tests/e2e/support/index.js`、`packages/vue-router/src/index.ts`、`packages/vue/src/index.ts`、`packages/vue/test/base/src/router/index.ts`、`packages/vue/test/base/tests/e2e/plugins/index.js`、`packages/vue/test/base/tests/e2e/support/index.js`

## 4. 关键设计决策（ADR）

每条固定六字段：决策 / 替代 / 代价 / 证据 / 可复用规则 / 边界·反模式。

### ADR-1 · t1: 核心包构建时生成 Vue 组件绑定

- **决策**：核心包构建时生成 Vue 组件绑定
- **替代**：在 Vue 包内手写组件封装
- **代价**：构建顺序耦合，需先构建 core
- **证据**：`packages/vue/README.md:9`
- **可复用规则**：跨框架绑定由核心构建生成，避免手写重复封装
- **边界/反模式**：仅适合组件数量大且 API 稳定的库；小规模或强定制场景不适用

### ADR-2 · t2: 构建通过不代表类型干净，需单独 typecheck

- **决策**：构建通过不代表类型干净，需单独 typecheck
- **替代**：依赖 rollup 构建报告类型错误
- **代价**：CI 需额外跑 typecheck 步骤
- **证据**：`packages/vue/README.md:33`
- **可复用规则**：类型检查独立于构建，构建成功不等于类型正确
- **边界/反模式**：仅当构建工具把类型错误降级为警告时必要；严格构建可省略

### ADR-3 · t3: E2E 用 Cypress 在测试应用内跑

- **决策**：E2E 用 Cypress 在测试应用内跑
- **替代**：仅做单元测试
- **代价**：需先构建并 sync 本地改动
- **证据**：`packages/vue/README.md:34`
- **可复用规则**：跨框架集成用真实测试应用做 E2E 验证
- **边界/反模式**：适合组件交互与路由集成；纯逻辑工具函数用单测更划算

### ADR-4 · t4: PR 必须附带验证新功能的测试

- **决策**：PR 必须附带验证新功能的测试
- **替代**：仅靠人工回归
- **代价**：贡献门槛提高，评审周期变长
- **证据**：`packages/vue/README.md:38`
- **可复用规则**：缺陷修复与功能 PR 需带新测试
- **边界/反模式**：适合长期维护的公共库；一次性脚本或实验分支可放宽

## 5. 扩展与改造路径

[未获得] 未识别到显式插件/注册点。

[判断] 新增能力的静态路径（需按实际代码复核）：

1. 在入口处接入参数/配置（入口候选：`core/custom-rules/index.js`, `core/src/index.ts`, `core/src/utils/browser/index.ts`, `core/src/utils/content/index.ts`, `core/src/utils/floating-point/index.ts`, `core/src/utils/focus-controller/index.ts`, `core/src/utils/forms/index.ts`, `core/src/utils/gesture/index.ts`, `core/src/utils/logging/index.ts`, `core/src/utils/menu-controller/index.ts`, `core/src/utils/rtl/index.ts`, `core/src/utils/sanitization/index.ts`, `core/src/utils/tap-click/index.ts`, `core/src/utils/test/playwright/index.ts`, `core/src/utils/test/playwright/matchers/index.ts`, `core/src/utils/test/playwright/page/utils/index.ts`, `core/src/utils/test/playwright/viewports/index.ts`, `core/src/utils/transition/index.ts`, `packages/angular/schematics/add/index.ts`, `packages/angular/src/common/directives/control-value-accessors/index.ts`, `packages/angular/src/common/index.ts`, `packages/angular/src/lazy/directives/control-value-accessors/index.ts`, `packages/angular/src/lazy/directives/validators/index.ts`, `packages/angular/src/lazy/index.ts`, `packages/angular/src/standalone/directives/index.ts`, `packages/angular/src/standalone/index.ts`, `packages/angular/test/base/src/app/lazy/keep-contents-mounted/index.ts`, `packages/angular/test/base/src/app/lazy/modal-dynamic-wrapper/index.ts`, `packages/angular/test/base/src/app/lazy/modal-inline/index.ts`, `packages/angular/test/base/src/app/lazy/modal-sheet-inline/index.ts`, `packages/angular/test/base/src/app/lazy/overlays-inline/index.ts`, `packages/angular/test/base/src/app/lazy/popover-inline/index.ts`, `packages/angular/test/base/src/app/lazy/version-test/index.ts`, `packages/migrate/src/migrations/index.ts`, `packages/react-router/src/index.ts`, `packages/react-router/test/base/src/utils/index.ts`, `packages/react-router/test/base/tests/e2e/plugins/index.js`, `packages/react-router/test/base/tests/e2e/support/index.js`, `packages/react/__mocks__/@ionic/core/loader/index.js`, `packages/react/__mocks__/ionicons/icons/index.js`, `packages/react/__mocks__/ionicons/index.js`, `packages/react/src/components/index.ts`, `packages/react/src/components/react-component-lib/index.ts`, `packages/react/src/index.ts`, `packages/react/src/lifecycle/index.ts`, `packages/react/src/models/index.ts`, `packages/react/src/routing/index.ts`, `packages/react/test/base/tests/e2e/plugins/index.js`, `packages/react/test/base/tests/e2e/support/index.js`, `packages/vue-router/src/index.ts`, `packages/vue/src/index.ts`, `packages/vue/test/base/src/router/index.ts`, `packages/vue/test/base/tests/e2e/plugins/index.js`, `packages/vue/test/base/tests/e2e/support/index.js`, `core`）；
2. 复用上表中的注册/分派结构，实现新的后端或适配器；
3. 补对应测试与文档，再走发布流程。

- 扩展文档：[未获得]
- 改造成本：[未获得] 需要先确认契约稳定性与测试覆盖，本报告不估算人日。

## 6. 经验卡

### 经验 1 · 跨框架绑定由核心构建生成，避免手写重复封装

- **证据**：`packages/vue/README.md:9`（来自 ionic-team/ionic-framework）
- **适用边界**：仅适合组件数量大且 API 稳定的库；小规模或强定制场景不适用
- **反模式**：在边界之外照搬「核心包构建时生成 Vue 组件绑定」，代价会变成「构建顺序耦合，需先构建 core」
- **如果我来做**：先确认边界成立，再选择「核心包构建时生成 Vue 组件绑定」而非「在 Vue 包内手写组件封装」

### 经验 2 · 类型检查独立于构建，构建成功不等于类型正确

- **证据**：`packages/vue/README.md:33`（来自 ionic-team/ionic-framework）
- **适用边界**：仅当构建工具把类型错误降级为警告时必要；严格构建可省略
- **反模式**：在边界之外照搬「构建通过不代表类型干净，需单独 typecheck」，代价会变成「CI 需额外跑 typecheck 步骤」
- **如果我来做**：先确认边界成立，再选择「构建通过不代表类型干净，需单独 typecheck」而非「依赖 rollup 构建报告类型错误」

### 经验 3 · 跨框架集成用真实测试应用做 E2E 验证

- **证据**：`packages/vue/README.md:34`（来自 ionic-team/ionic-framework）
- **适用边界**：适合组件交互与路由集成；纯逻辑工具函数用单测更划算
- **反模式**：在边界之外照搬「E2E 用 Cypress 在测试应用内跑」，代价会变成「需先构建并 sync 本地改动」
- **如果我来做**：先确认边界成立，再选择「E2E 用 Cypress 在测试应用内跑」而非「仅做单元测试」

### 经验 4 · 缺陷修复与功能 PR 需带新测试

- **证据**：`packages/vue/README.md:38`（来自 ionic-team/ionic-framework）
- **适用边界**：适合长期维护的公共库；一次性脚本或实验分支可放宽
- **反模式**：在边界之外照搬「PR 必须附带验证新功能的测试」，代价会变成「贡献门槛提高，评审周期变长」
- **如果我来做**：先确认边界成立，再选择「PR 必须附带验证新功能的测试」而非「仅靠人工回归」

## 附录 A 证据索引与未知项

### A1. 代码证据索引

| id | 决策 | 证据 |
|---|---|---|
| t1 | 核心包构建时生成 Vue 组件绑定 | `packages/vue/README.md:9` |
| t2 | 构建通过不代表类型干净，需单独 typecheck | `packages/vue/README.md:33` |
| t3 | E2E 用 Cypress 在测试应用内跑 | `packages/vue/README.md:34` |
| t4 | PR 必须附带验证新功能的测试 | `packages/vue/README.md:38` |

- 置信度：med
- 架构范式标签：广适配、模块化

### A2. 外部资料

- 来源：deepwiki
- url：https://deepwiki.com/ionic-team/ionic-framework
- fetched_at：2026-12-21T20:09:41Z
- sha256：`f0de9cd22c3b7d45bfdd250baca5e4ebcf9ada7c72617a0f328e334d37d50f16`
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

[事实] 主许可证 **MIT**；组织类型 —；治理文档：有。

[未获得] 依赖链是否存在 GPL/AGPL、模型权重与数据集许可、CLA 要求；这些必须人工或由后续数据源补齐，本报告不给出「可商用」结论。

### B2. 维护状态与风险

[事实] 贡献者 392 人，Top1 占比 17.20%；近 90 天 / 365 天提交 236 / 610 次；最近提交距今 3 天，维护状态「active」。

- Top1 贡献者占比 17.20%，决策集中度需关注

### B3. 运行与工程体系

[事实] 仓库约 10,692 个文件、106.6 MiB；本次采集 20 个源码切片（tarball `1db13fff8d1d1cac`）。
[事实] 语言构成：CSS 0.29%、Dockerfile 0.00%、HTML 19.86%、Java 0.02%、JavaScript 2.56%、SCSS 7.79%、Shell 0.98%、TypeScript 67.57%、Vue 0.94%；硬件 vendors=[]、kernel_langs=[]。

[未获得] 构建脚本、依赖安装、测试体系、CI/CD、配置与 secret 管理未采集；本报告不能回答「能否在目标环境跑起来」。

**特征卡已知限制**：

- 证据来自 20 个源码切片的逐行扫描，未覆盖文件不计入
- issue_close_ratio_90d 需 search API，L0/L1 未调用
- cncf_or_foundation 与 Organization 的 org_type 细分需人工判定，置 null

### B4. 运行元数据与成本

| 项 | 值 |
|---|---|
| 仓库 | ionic-team/ionic-framework |
| commit | `8f055aa32b12a0fd7c4601a14f277c697eb58eb9` |
| 分析基准时间 (as-of) | 2026-12-21T10:40:51Z |
| 通道 / 领域 | classic / 未指定 |
| 请求档位 (requested_depth) | fast |
| **实际档位** (actual_depth) | fast |
| 降级原因 (reason) | baseline — 按通道基线 |
| 配额状态 (quota_state) | strong 0/1、fast 0/5（周起点 2026-12-21）；tokens 周 0/2000000、月 161970/6000000（月起点 2026-12-01） |
| 快照 sha256 | `4af2eb33992528f2a5e826593383b94213229765e92a034fdaba9c3f5b9ef0fe` |
| 成本说明 | 本次 ¥0.0173（模型调用 1 次）；输入 7,430 tok / 命中 256 tok / 输出 372 tok |
| 累计 | 本周 ¥0.0173 / 7,802 tok；本月 ¥0.3840 / 169,772 tok |
| 单价 | deepseek-flash 输入未命中 ¥2/M · 缓存命中 ¥0.04/M · 输出 ¥8/M（官方中文页，核对 2026-11-03，取高峰价；低谷约为一半） |
| 口径 | 本次分析的成本（不含开发期重复调用）；账户累计见 cost；成本说明同 as-of 重跑不变（幂等优先）；两者不一致是设计，不是 bug |

**档位决策链路**：

1. L1 通道基线：classic → strong；自动链按 auto_default=fast 取更省档位 → fast（非 L4 人工 override）
2. 凭据：齐全
3. L2 周配额：fast 已用 0/5，未用满
4. L3 预算：估算 2693 × 安全系数 1.3 = 3500 tok（单选上限 120000），周 0/2000000
5. 结论：实际档位 fast（按通道基线）

**上下文组装**（裁剪发生在调用之前）：

| 块 | 优先级 | 估算 token |
|---|---|---|
| featcard | 1 | 2,260 |
| readme | 2 | 433 |

- 丢弃：—
- 合计 2,693 / 上限 120,000

### B5. 特征卡摘要

- 卡文件：`data/featcards/ionic-team__ionic-framework__8f055aa32b12a0fd7c4601a14f277c697eb58eb9.json`（schema 1.0）
- 入口文件：core/custom-rules/index.js, core/src/index.ts, core/src/utils/browser/index.ts, core/src/utils/content/index.ts, core/src/utils/floating-point/index.ts, core/src/utils/focus-controller/index.ts, core/src/utils/forms/index.ts, core/src/utils/gesture/index.ts, core/src/utils/logging/index.ts, core/src/utils/menu-controller/index.ts, core/src/utils/rtl/index.ts, core/src/utils/sanitization/index.ts, core/src/utils/tap-click/index.ts, core/src/utils/test/playwright/index.ts, core/src/utils/test/playwright/matchers/index.ts, core/src/utils/test/playwright/page/utils/index.ts, core/src/utils/test/playwright/viewports/index.ts, core/src/utils/transition/index.ts, packages/angular/schematics/add/index.ts, packages/angular/src/common/directives/control-value-accessors/index.ts, packages/angular/src/common/index.ts, packages/angular/src/lazy/directives/control-value-accessors/index.ts, packages/angular/src/lazy/directives/validators/index.ts, packages/angular/src/lazy/index.ts, packages/angular/src/standalone/directives/index.ts, packages/angular/src/standalone/index.ts, packages/angular/test/base/src/app/lazy/keep-contents-mounted/index.ts, packages/angular/test/base/src/app/lazy/modal-dynamic-wrapper/index.ts, packages/angular/test/base/src/app/lazy/modal-inline/index.ts, packages/angular/test/base/src/app/lazy/modal-sheet-inline/index.ts, packages/angular/test/base/src/app/lazy/overlays-inline/index.ts, packages/angular/test/base/src/app/lazy/popover-inline/index.ts, packages/angular/test/base/src/app/lazy/version-test/index.ts, packages/migrate/src/migrations/index.ts, packages/react-router/src/index.ts, packages/react-router/test/base/src/utils/index.ts, packages/react-router/test/base/tests/e2e/plugins/index.js, packages/react-router/test/base/tests/e2e/support/index.js, packages/react/__mocks__/@ionic/core/loader/index.js, packages/react/__mocks__/ionicons/icons/index.js, packages/react/__mocks__/ionicons/index.js, packages/react/src/components/index.ts, packages/react/src/components/react-component-lib/index.ts, packages/react/src/index.ts, packages/react/src/lifecycle/index.ts, packages/react/src/models/index.ts, packages/react/src/routing/index.ts, packages/react/test/base/tests/e2e/plugins/index.js, packages/react/test/base/tests/e2e/support/index.js, packages/vue-router/src/index.ts, packages/vue/src/index.ts, packages/vue/test/base/src/router/index.ts, packages/vue/test/base/tests/e2e/plugins/index.js, packages/vue/test/base/tests/e2e/support/index.js
- 最大目录深度：13；monorepo：是
- 源码切片：20 个文件（tarball `1db13fff8d1d1cac`）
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
| Star / Fork | 52,829 / 13,291 |
| 被依赖 (Used by) | — |
| 贡献者 / Top1 占比 | 392 / 17.20% |
| Top10 贡献集中度 | 79.84% |
| 90 天 / 365 天提交 | 236 / 610 |
| 最近提交 / 距今天数 | 2026-12-18T19:41:58Z / 3 |
| 维护状态 | active |
| 项目年龄 / 发布数(365d) | 4,871 天 / 45 |
| 组织类型 / 许可证 | — / MIT |
| 文件数 / 体积 | 10,692 / 106.6 MiB |
| 内部模块依赖边 | 0 |

**语言构成**：CSS 0.29%、Dockerfile 0.00%、HTML 19.86%、Java 0.02%、JavaScript 2.56%、SCSS 7.79%、Shell 0.98%、TypeScript 67.57%、Vue 0.94%

**模块体量 Top10**

| 模块 | 文件数 | 字节 |
|---|---|---|
| core | 9,135 | 98,879,008 |
| packages | 1,463 | 10,952,128 |
| . | 13 | 1,021,929 |
| CHANGELOG_ARCHIVE | 2 | 384,916 |
| docs | 25 | 210,092 |
| BREAKING_ARCHIVE | 5 | 123,057 |
| .github | 45 | 109,813 |
| scripts | 2 | 66,157 |
| .scripts | 1 | 241 |
| .stackblitz | 1 | 116 |

**未获得的指标**：

- `used_by`：GitHub 无公开 API；L0 标注为未获得，不估算
