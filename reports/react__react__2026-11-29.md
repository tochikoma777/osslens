# react/react 深度分析

> 阅读档位：选型尽调（profile=adoption_due_diligence）
> 注意力预算：定位 15 / 架构 15 / 抽象 10 / ADR 10 / 扩展 5 / 经验卡 0 / 工程维护 45
> 证据约定：[事实] 确定性提取 · [判断] 有 file:line 或文档锚点 · [未获得] 当前未采集

## 导读

> **是什么**：The library for web and native user interfaces.
> **架构一句话**：[判断] 顶层以 `packages`、`compiler`、`fixtures` 为主，入口为 `compiler/apps/playground/components/index.ts`（静态结构判断，未做动态跟踪）。
> **最大风险**：Top1 贡献者占比 10.62%，决策集中度需关注
> **不适合**：需要稳定 API/长期支持承诺的场景，请先核对发布节奏与维护状态；依赖链许可证与权重许可能力当前未采集，不能据此做出商用结论。

## 1. 项目定位与目标

[事实] react/react 属于 `frontend` 领域、`classic` 通道，主语言 JavaScript（48%），252,923 stars / 51,898 forks。

[事实] 项目自述：The library for web and native user interfaces.。

[事实] README 摘要：[未获得] 本次未获得可用 README 文本。

- **目标用户**：[判断] 应用与平台开发者
- **替代方案与差异**：[未获得] 本次未采集竞品对比与 roadmap，不得据此推断「没有替代品」。
- **不解决什么**：[未获得] 没有路线图与 issue 语料，无法可靠界定能力边界。

[判断] 阶段信号：仓库已存在 4,937 天，近一年发布 31 个版本，最近提交距今 4 天，维护状态「active」。这只说明是否仍在维护，不等于成熟度结论。

## 2. 架构全景

### 2.1 上下文边界

[判断] 架构说明文档：`README.md`, `compiler/packages/babel-plugin-react-compiler/docs/passes/README.md`, `compiler/packages/snap/src/sprout/README.md`, `fixtures/dom/src/components/fixtures/text-inputs/README.md`, `fixtures/flight-ssr-bench/README.md`；边界结论来自文档与目录结构，未经运行验证。
[事实] 硬件/内核线索：vendors=[]、kernel_langs=[]。

### 2.2 模块职责

| 模块 | 文件数 | 职责（启发式） |
|---|---:|---|
| `packages` | 2,136 | 业务实现（职责需人工确认） |
| `compiler` | 4,303 | 业务实现（职责需人工确认） |
| `fixtures` | 563 | 业务实现（职责需人工确认） |
| `scripts` | 198 | 脚本与工具 |
| `.` | 27 | 业务实现（职责需人工确认） |

### 2.3 一次调用的路径（运行时视图）

[判断] 静态推断：`compiler/apps/playground/components/index.ts`, `compiler/apps/playground/hooks/index.ts`, `compiler/apps/playground/lib/stores/index.ts`, `compiler/packages/babel-plugin-react-compiler-rust/src/index.ts`, `compiler/packages/babel-plugin-react-compiler/src/Entrypoint/index.ts`, `compiler/packages/babel-plugin-react-compiler/src/HIR/index.ts`, `compiler/packages/babel-plugin-react-compiler/src/Inference/index.ts`, `compiler/packages/babel-plugin-react-compiler/src/Optimization/index.ts`, `compiler/packages/babel-plugin-react-compiler/src/ReactiveScopes/index.ts`, `compiler/packages/babel-plugin-react-compiler/src/SSA/index.ts`, `compiler/packages/babel-plugin-react-compiler/src/Transform/index.ts`, `compiler/packages/babel-plugin-react-compiler/src/TypeInference/index.ts`, `compiler/packages/babel-plugin-react-compiler/src/Validation/index.ts`, `compiler/packages/babel-plugin-react-compiler/src/index.ts`, `compiler/packages/eslint-plugin-react-compiler/src/index.ts`, `compiler/packages/react-compiler-healthcheck/src/index.ts`, `compiler/packages/react-compiler-runtime/src/index.ts`, `compiler/packages/react-forgive/server/src/compiler/index.ts`, `compiler/packages/react-forgive/server/src/index.ts`, `compiler/packages/react-mcp-server/src/compiler/index.ts`, `compiler/packages/react-mcp-server/src/index.ts`, `compiler/packages/snap/src/sprout/index.ts`, `fixtures/attribute-behavior/src/index.js`, `fixtures/concurrent/time-slicing/src/index.js`, `fixtures/dom/src/components/fixtures/buttons/index.js`, `fixtures/dom/src/components/fixtures/custom-elements/index.js`, `fixtures/dom/src/components/fixtures/date-inputs/index.js`, `fixtures/dom/src/components/fixtures/email-inputs/index.js`, `fixtures/dom/src/components/fixtures/error-handling/index.js`, `fixtures/dom/src/components/fixtures/event-pooling/index.js`, `fixtures/dom/src/components/fixtures/form-actions/index.js`, `fixtures/dom/src/components/fixtures/form-state/index.js`, `fixtures/dom/src/components/fixtures/fragment-refs/index.js`, `fixtures/dom/src/components/fixtures/hydration/index.js`, `fixtures/dom/src/components/fixtures/index.js`, `fixtures/dom/src/components/fixtures/input-change-events/index.js`, `fixtures/dom/src/components/fixtures/media-events/index.js`, `fixtures/dom/src/components/fixtures/mouse-events/index.js`, `fixtures/dom/src/components/fixtures/number-inputs/index.js`, `fixtures/dom/src/components/fixtures/password-inputs/index.js`, `fixtures/dom/src/components/fixtures/pointer-events/index.js`, `fixtures/dom/src/components/fixtures/progress/index.js`, `fixtures/dom/src/components/fixtures/range-inputs/index.js`, `fixtures/dom/src/components/fixtures/selection-events/index.js`, `fixtures/dom/src/components/fixtures/selects/index.js`, `fixtures/dom/src/components/fixtures/suspense/index.js`, `fixtures/dom/src/components/fixtures/text-inputs/index.js`, `fixtures/dom/src/components/fixtures/textareas/index.js`, `fixtures/dom/src/index.js`, `fixtures/eslint-v10/index.js`, `fixtures/eslint-v6/index.js`, `fixtures/eslint-v7/index.js`, `fixtures/eslint-v8/index.js`, `fixtures/eslint-v9/index.js`, `fixtures/expiration/src/index.js`, `fixtures/fiber-debugger/src/index.js`, `fixtures/fizz/src/index.js`, `fixtures/flight-esm/src/index.js`, `fixtures/flight/src/index.js`, `fixtures/nesting/src/index.js`, `fixtures/nesting/src/modern/index.js`, `fixtures/owner-stacks/src/index.js`, `fixtures/ssr/server/index.js`, `fixtures/ssr/src/index.js`, `fixtures/ssr2/src/index.js`, `fixtures/view-transition/server/index.js`, `fixtures/view-transition/src/index.js`, `packages/dom-event-testing-library/index.js`, `packages/eslint-plugin-react-hooks/index.js`, `packages/eslint-plugin-react-hooks/npm/index.js`, `packages/eslint-plugin-react-hooks/src/index.ts`, `packages/internal-test-utils/index.js`, `packages/jest-react/index.js`, `packages/jest-react/npm/index.js`, `packages/react-art/index.js`, `packages/react-art/npm/index.js`, `packages/react-cache/index.js`, `packages/react-cache/npm/index.js`, `packages/react-debug-tools/index.js`, `packages/react-debug-tools/npm/index.js`, `packages/react-devtools-cdt-mcp/fixtures/app/index.js`, `packages/react-devtools-cdt-mcp/src/index.js`, `packages/react-devtools-extensions/src/background/index.js`, `packages/react-devtools-extensions/src/main/index.js`, `packages/react-devtools-facade/index.js`, `packages/react-devtools-shared/src/backend/index.js`, `packages/react-devtools-shared/src/backend/utils/index.js`, `packages/react-devtools-shared/src/backend/views/Highlighter/index.js`, `packages/react-devtools-shared/src/backend/views/TraceUpdates/index.js`, `packages/react-devtools-shared/src/devtools/index.js`, `packages/react-devtools-shared/src/devtools/views/Components/NativeStyleEditor/index.js`, `packages/react-devtools-shared/src/devtools/views/ErrorBoundary/index.js`, `packages/react-devtools-shared/src/hooks/__tests__/__source__/__compiled__/bundle/index.js`, `packages/react-devtools-shared/src/hooks/__tests__/__source__/__compiled__/external/fb-sources-extended/index-map/index.js`, `packages/react-devtools-shared/src/hooks/__tests__/__source__/__compiled__/external/fb-sources-extended/index.js`, `packages/react-devtools-shared/src/hooks/__tests__/__source__/__compiled__/external/index-map/index.js`, `packages/react-devtools-shared/src/hooks/__tests__/__source__/__compiled__/external/index.js`, `packages/react-devtools-shared/src/hooks/__tests__/__source__/__compiled__/external/react-sources-extended/index-map/index.js`, `packages/react-devtools-shared/src/hooks/__tests__/__source__/__compiled__/external/react-sources-extended/index.js`, `packages/react-devtools-shared/src/hooks/__tests__/__source__/__compiled__/inline/fb-sources-extended/index-map/index.js`, `packages/react-devtools-shared/src/hooks/__tests__/__source__/__compiled__/inline/fb-sources-extended/index.js`, `packages/react-devtools-shared/src/hooks/__tests__/__source__/__compiled__/inline/index-map/index.js`, `packages/react-devtools-shared/src/hooks/__tests__/__source__/__compiled__/inline/index.js`, `packages/react-devtools-shared/src/hooks/__tests__/__source__/__compiled__/inline/react-sources-extended/index-map/index.js`, `packages/react-devtools-shared/src/hooks/__tests__/__source__/__compiled__/inline/react-sources-extended/index.js`, `packages/react-devtools-shared/src/hooks/__tests__/__source__/__compiled__/no-columns/index.js`, `packages/react-devtools-shared/src/hooks/__tests__/__source__/index.js`, `packages/react-devtools-shared/src/hooks/parseHookNames/index.js`, `packages/react-devtools-shell/src/app/ActivityTree/index.js`, `packages/react-devtools-shell/src/app/DeeplyNestedComponents/index.js`, `packages/react-devtools-shell/src/app/EditableProps/index.js`, `packages/react-devtools-shell/src/app/ElementTypes/index.js`, `packages/react-devtools-shell/src/app/ErrorBoundaries/index.js`, `packages/react-devtools-shell/src/app/Hydration/index.js`, `packages/react-devtools-shell/src/app/Iframe/index.js`, `packages/react-devtools-shell/src/app/InlineWarnings/index.js`, `packages/react-devtools-shell/src/app/InspectableElements/index.js`, `packages/react-devtools-shell/src/app/PartiallyStrictApp/index.js`, `packages/react-devtools-shell/src/app/ReactNativeWeb/index.js`, `packages/react-devtools-shell/src/app/SearchableTable/index.js`, `packages/react-devtools-shell/src/app/Segments/index.js`, `packages/react-devtools-shell/src/app/SuspenseTree/index.js`, `packages/react-devtools-shell/src/app/ToDoList/index.js`, `packages/react-devtools-shell/src/app/Toggle/index.js`, `packages/react-devtools-shell/src/app/TraceUpdatesTest/index.js`, `packages/react-devtools-shell/src/app/index.js`, `packages/react-devtools-shell/src/perf-regression/apps/index.js`, `packages/react-dom/index.js`, `packages/react-dom/npm/index.js`, `packages/react-is/index.js`, `packages/react-is/npm/index.js`, `packages/react-markup/index.js`, `packages/react-markup/npm/index.js`, `packages/react-noop-renderer/index.js`, `packages/react-noop-renderer/npm/index.js`, `packages/react-reconciler/index.js`, `packages/react-reconciler/npm/index.js`, `packages/react-server-dom-esm/index.js`, `packages/react-server-dom-esm/npm/index.js`, `packages/react-server-dom-parcel/index.js`, `packages/react-server-dom-parcel/npm/index.js`, `packages/react-server-dom-turbopack/index.js`, `packages/react-server-dom-turbopack/npm/index.js`, `packages/react-server-dom-unbundled/index.js`, `packages/react-server-dom-unbundled/npm/index.js`, `packages/react-server-dom-webpack/index.js`, `packages/react-server-dom-webpack/npm/index.js`, `packages/react-server/index.js`, `packages/react-server/npm/index.js`, `packages/react-suspense-test-utils/index.js`, `packages/react-suspense-test-utils/npm/index.js`, `packages/react-test-renderer/index.js`, `packages/react-test-renderer/npm/index.js`, `packages/react/index.js`, `packages/react/npm/index.js`, `packages/scheduler/index.js`, `packages/scheduler/npm/index.js`, `packages/use-subscription/index.js`, `packages/use-subscription/npm/index.js`, `packages/use-sync-external-store/index.js`, `packages/use-sync-external-store/npm/index.js`, `packages/use-sync-external-store/npm/shim/index.js`, `packages/use-sync-external-store/shim/index.js`, `scripts/eslint-rules/index.js`, `scripts/eslint/index.js`, `scripts/prettier/index.js`, `scripts/rollup/validate/index.js`, `scripts/tasks/generate-changelog/index.js` → 输出。内部 import 边约 0 条，只用于判断调用方向；**未做运行时跟踪**，参数与分支需读源码确认。

### 2.4 数据与控制流

[未获得] 未检测到并行/缓存轴证据；不代表项目中不存在。

```mermaid
graph TD
  A[无可提取的内部模块依赖边]
```

## 3. 核心抽象与契约

[未获得] 本次源码切片未识别到显式接口/注册模式；这不等于项目没有抽象层，只说明当前采集粒度不足。

入口候选（可作为契约阅读起点）：`compiler/apps/playground/components/index.ts`、`compiler/apps/playground/hooks/index.ts`、`compiler/apps/playground/lib/stores/index.ts`、`compiler/packages/babel-plugin-react-compiler-rust/src/index.ts`、`compiler/packages/babel-plugin-react-compiler/src/Entrypoint/index.ts`、`compiler/packages/babel-plugin-react-compiler/src/HIR/index.ts`、`compiler/packages/babel-plugin-react-compiler/src/Inference/index.ts`、`compiler/packages/babel-plugin-react-compiler/src/Optimization/index.ts`、`compiler/packages/babel-plugin-react-compiler/src/ReactiveScopes/index.ts`、`compiler/packages/babel-plugin-react-compiler/src/SSA/index.ts`、`compiler/packages/babel-plugin-react-compiler/src/Transform/index.ts`、`compiler/packages/babel-plugin-react-compiler/src/TypeInference/index.ts`、`compiler/packages/babel-plugin-react-compiler/src/Validation/index.ts`、`compiler/packages/babel-plugin-react-compiler/src/index.ts`、`compiler/packages/eslint-plugin-react-compiler/src/index.ts`、`compiler/packages/react-compiler-healthcheck/src/index.ts`、`compiler/packages/react-compiler-runtime/src/index.ts`、`compiler/packages/react-forgive/server/src/compiler/index.ts`、`compiler/packages/react-forgive/server/src/index.ts`、`compiler/packages/react-mcp-server/src/compiler/index.ts`、`compiler/packages/react-mcp-server/src/index.ts`、`compiler/packages/snap/src/sprout/index.ts`、`fixtures/attribute-behavior/src/index.js`、`fixtures/concurrent/time-slicing/src/index.js`、`fixtures/dom/src/components/fixtures/buttons/index.js`、`fixtures/dom/src/components/fixtures/custom-elements/index.js`、`fixtures/dom/src/components/fixtures/date-inputs/index.js`、`fixtures/dom/src/components/fixtures/email-inputs/index.js`、`fixtures/dom/src/components/fixtures/error-handling/index.js`、`fixtures/dom/src/components/fixtures/event-pooling/index.js`、`fixtures/dom/src/components/fixtures/form-actions/index.js`、`fixtures/dom/src/components/fixtures/form-state/index.js`、`fixtures/dom/src/components/fixtures/fragment-refs/index.js`、`fixtures/dom/src/components/fixtures/hydration/index.js`、`fixtures/dom/src/components/fixtures/index.js`、`fixtures/dom/src/components/fixtures/input-change-events/index.js`、`fixtures/dom/src/components/fixtures/media-events/index.js`、`fixtures/dom/src/components/fixtures/mouse-events/index.js`、`fixtures/dom/src/components/fixtures/number-inputs/index.js`、`fixtures/dom/src/components/fixtures/password-inputs/index.js`、`fixtures/dom/src/components/fixtures/pointer-events/index.js`、`fixtures/dom/src/components/fixtures/progress/index.js`、`fixtures/dom/src/components/fixtures/range-inputs/index.js`、`fixtures/dom/src/components/fixtures/selection-events/index.js`、`fixtures/dom/src/components/fixtures/selects/index.js`、`fixtures/dom/src/components/fixtures/suspense/index.js`、`fixtures/dom/src/components/fixtures/text-inputs/index.js`、`fixtures/dom/src/components/fixtures/textareas/index.js`、`fixtures/dom/src/index.js`、`fixtures/eslint-v10/index.js`、`fixtures/eslint-v6/index.js`、`fixtures/eslint-v7/index.js`、`fixtures/eslint-v8/index.js`、`fixtures/eslint-v9/index.js`、`fixtures/expiration/src/index.js`、`fixtures/fiber-debugger/src/index.js`、`fixtures/fizz/src/index.js`、`fixtures/flight-esm/src/index.js`、`fixtures/flight/src/index.js`、`fixtures/nesting/src/index.js`、`fixtures/nesting/src/modern/index.js`、`fixtures/owner-stacks/src/index.js`、`fixtures/ssr/server/index.js`、`fixtures/ssr/src/index.js`、`fixtures/ssr2/src/index.js`、`fixtures/view-transition/server/index.js`、`fixtures/view-transition/src/index.js`、`packages/dom-event-testing-library/index.js`、`packages/eslint-plugin-react-hooks/index.js`、`packages/eslint-plugin-react-hooks/npm/index.js`、`packages/eslint-plugin-react-hooks/src/index.ts`、`packages/internal-test-utils/index.js`、`packages/jest-react/index.js`、`packages/jest-react/npm/index.js`、`packages/react-art/index.js`、`packages/react-art/npm/index.js`、`packages/react-cache/index.js`、`packages/react-cache/npm/index.js`、`packages/react-debug-tools/index.js`、`packages/react-debug-tools/npm/index.js`、`packages/react-devtools-cdt-mcp/fixtures/app/index.js`、`packages/react-devtools-cdt-mcp/src/index.js`、`packages/react-devtools-extensions/src/background/index.js`、`packages/react-devtools-extensions/src/main/index.js`、`packages/react-devtools-facade/index.js`、`packages/react-devtools-shared/src/backend/index.js`、`packages/react-devtools-shared/src/backend/utils/index.js`、`packages/react-devtools-shared/src/backend/views/Highlighter/index.js`、`packages/react-devtools-shared/src/backend/views/TraceUpdates/index.js`、`packages/react-devtools-shared/src/devtools/index.js`、`packages/react-devtools-shared/src/devtools/views/Components/NativeStyleEditor/index.js`、`packages/react-devtools-shared/src/devtools/views/ErrorBoundary/index.js`、`packages/react-devtools-shared/src/hooks/__tests__/__source__/__compiled__/bundle/index.js`、`packages/react-devtools-shared/src/hooks/__tests__/__source__/__compiled__/external/fb-sources-extended/index-map/index.js`、`packages/react-devtools-shared/src/hooks/__tests__/__source__/__compiled__/external/fb-sources-extended/index.js`、`packages/react-devtools-shared/src/hooks/__tests__/__source__/__compiled__/external/index-map/index.js`、`packages/react-devtools-shared/src/hooks/__tests__/__source__/__compiled__/external/index.js`、`packages/react-devtools-shared/src/hooks/__tests__/__source__/__compiled__/external/react-sources-extended/index-map/index.js`、`packages/react-devtools-shared/src/hooks/__tests__/__source__/__compiled__/external/react-sources-extended/index.js`、`packages/react-devtools-shared/src/hooks/__tests__/__source__/__compiled__/inline/fb-sources-extended/index-map/index.js`、`packages/react-devtools-shared/src/hooks/__tests__/__source__/__compiled__/inline/fb-sources-extended/index.js`、`packages/react-devtools-shared/src/hooks/__tests__/__source__/__compiled__/inline/index-map/index.js`、`packages/react-devtools-shared/src/hooks/__tests__/__source__/__compiled__/inline/index.js`、`packages/react-devtools-shared/src/hooks/__tests__/__source__/__compiled__/inline/react-sources-extended/index-map/index.js`、`packages/react-devtools-shared/src/hooks/__tests__/__source__/__compiled__/inline/react-sources-extended/index.js`、`packages/react-devtools-shared/src/hooks/__tests__/__source__/__compiled__/no-columns/index.js`、`packages/react-devtools-shared/src/hooks/__tests__/__source__/index.js`、`packages/react-devtools-shared/src/hooks/parseHookNames/index.js`、`packages/react-devtools-shell/src/app/ActivityTree/index.js`、`packages/react-devtools-shell/src/app/DeeplyNestedComponents/index.js`、`packages/react-devtools-shell/src/app/EditableProps/index.js`、`packages/react-devtools-shell/src/app/ElementTypes/index.js`、`packages/react-devtools-shell/src/app/ErrorBoundaries/index.js`、`packages/react-devtools-shell/src/app/Hydration/index.js`、`packages/react-devtools-shell/src/app/Iframe/index.js`、`packages/react-devtools-shell/src/app/InlineWarnings/index.js`、`packages/react-devtools-shell/src/app/InspectableElements/index.js`、`packages/react-devtools-shell/src/app/PartiallyStrictApp/index.js`、`packages/react-devtools-shell/src/app/ReactNativeWeb/index.js`、`packages/react-devtools-shell/src/app/SearchableTable/index.js`、`packages/react-devtools-shell/src/app/Segments/index.js`、`packages/react-devtools-shell/src/app/SuspenseTree/index.js`、`packages/react-devtools-shell/src/app/ToDoList/index.js`、`packages/react-devtools-shell/src/app/Toggle/index.js`、`packages/react-devtools-shell/src/app/TraceUpdatesTest/index.js`、`packages/react-devtools-shell/src/app/index.js`、`packages/react-devtools-shell/src/perf-regression/apps/index.js`、`packages/react-dom/index.js`、`packages/react-dom/npm/index.js`、`packages/react-is/index.js`、`packages/react-is/npm/index.js`、`packages/react-markup/index.js`、`packages/react-markup/npm/index.js`、`packages/react-noop-renderer/index.js`、`packages/react-noop-renderer/npm/index.js`、`packages/react-reconciler/index.js`、`packages/react-reconciler/npm/index.js`、`packages/react-server-dom-esm/index.js`、`packages/react-server-dom-esm/npm/index.js`、`packages/react-server-dom-parcel/index.js`、`packages/react-server-dom-parcel/npm/index.js`、`packages/react-server-dom-turbopack/index.js`、`packages/react-server-dom-turbopack/npm/index.js`、`packages/react-server-dom-unbundled/index.js`、`packages/react-server-dom-unbundled/npm/index.js`、`packages/react-server-dom-webpack/index.js`、`packages/react-server-dom-webpack/npm/index.js`、`packages/react-server/index.js`、`packages/react-server/npm/index.js`、`packages/react-suspense-test-utils/index.js`、`packages/react-suspense-test-utils/npm/index.js`、`packages/react-test-renderer/index.js`、`packages/react-test-renderer/npm/index.js`、`packages/react/index.js`、`packages/react/npm/index.js`、`packages/scheduler/index.js`、`packages/scheduler/npm/index.js`、`packages/use-subscription/index.js`、`packages/use-subscription/npm/index.js`、`packages/use-sync-external-store/index.js`、`packages/use-sync-external-store/npm/index.js`、`packages/use-sync-external-store/npm/shim/index.js`、`packages/use-sync-external-store/shim/index.js`、`scripts/eslint-rules/index.js`、`scripts/eslint/index.js`、`scripts/prettier/index.js`、`scripts/rollup/validate/index.js`、`scripts/tasks/generate-changelog/index.js`

## 4. 关键设计决策（ADR）

[未获得] 本次未产出带证据的取舍；ADR 至少 3 条的要求未满足，不用通用判断填充。

## 5. 扩展与改造路径

[未获得] 未识别到显式插件/注册点。

[判断] 新增能力的静态路径（需按实际代码复核）：

1. 在入口处接入参数/配置（入口候选：`compiler/apps/playground/components/index.ts`, `compiler/apps/playground/hooks/index.ts`, `compiler/apps/playground/lib/stores/index.ts`, `compiler/packages/babel-plugin-react-compiler-rust/src/index.ts`, `compiler/packages/babel-plugin-react-compiler/src/Entrypoint/index.ts`, `compiler/packages/babel-plugin-react-compiler/src/HIR/index.ts`, `compiler/packages/babel-plugin-react-compiler/src/Inference/index.ts`, `compiler/packages/babel-plugin-react-compiler/src/Optimization/index.ts`, `compiler/packages/babel-plugin-react-compiler/src/ReactiveScopes/index.ts`, `compiler/packages/babel-plugin-react-compiler/src/SSA/index.ts`, `compiler/packages/babel-plugin-react-compiler/src/Transform/index.ts`, `compiler/packages/babel-plugin-react-compiler/src/TypeInference/index.ts`, `compiler/packages/babel-plugin-react-compiler/src/Validation/index.ts`, `compiler/packages/babel-plugin-react-compiler/src/index.ts`, `compiler/packages/eslint-plugin-react-compiler/src/index.ts`, `compiler/packages/react-compiler-healthcheck/src/index.ts`, `compiler/packages/react-compiler-runtime/src/index.ts`, `compiler/packages/react-forgive/server/src/compiler/index.ts`, `compiler/packages/react-forgive/server/src/index.ts`, `compiler/packages/react-mcp-server/src/compiler/index.ts`, `compiler/packages/react-mcp-server/src/index.ts`, `compiler/packages/snap/src/sprout/index.ts`, `fixtures/attribute-behavior/src/index.js`, `fixtures/concurrent/time-slicing/src/index.js`, `fixtures/dom/src/components/fixtures/buttons/index.js`, `fixtures/dom/src/components/fixtures/custom-elements/index.js`, `fixtures/dom/src/components/fixtures/date-inputs/index.js`, `fixtures/dom/src/components/fixtures/email-inputs/index.js`, `fixtures/dom/src/components/fixtures/error-handling/index.js`, `fixtures/dom/src/components/fixtures/event-pooling/index.js`, `fixtures/dom/src/components/fixtures/form-actions/index.js`, `fixtures/dom/src/components/fixtures/form-state/index.js`, `fixtures/dom/src/components/fixtures/fragment-refs/index.js`, `fixtures/dom/src/components/fixtures/hydration/index.js`, `fixtures/dom/src/components/fixtures/index.js`, `fixtures/dom/src/components/fixtures/input-change-events/index.js`, `fixtures/dom/src/components/fixtures/media-events/index.js`, `fixtures/dom/src/components/fixtures/mouse-events/index.js`, `fixtures/dom/src/components/fixtures/number-inputs/index.js`, `fixtures/dom/src/components/fixtures/password-inputs/index.js`, `fixtures/dom/src/components/fixtures/pointer-events/index.js`, `fixtures/dom/src/components/fixtures/progress/index.js`, `fixtures/dom/src/components/fixtures/range-inputs/index.js`, `fixtures/dom/src/components/fixtures/selection-events/index.js`, `fixtures/dom/src/components/fixtures/selects/index.js`, `fixtures/dom/src/components/fixtures/suspense/index.js`, `fixtures/dom/src/components/fixtures/text-inputs/index.js`, `fixtures/dom/src/components/fixtures/textareas/index.js`, `fixtures/dom/src/index.js`, `fixtures/eslint-v10/index.js`, `fixtures/eslint-v6/index.js`, `fixtures/eslint-v7/index.js`, `fixtures/eslint-v8/index.js`, `fixtures/eslint-v9/index.js`, `fixtures/expiration/src/index.js`, `fixtures/fiber-debugger/src/index.js`, `fixtures/fizz/src/index.js`, `fixtures/flight-esm/src/index.js`, `fixtures/flight/src/index.js`, `fixtures/nesting/src/index.js`, `fixtures/nesting/src/modern/index.js`, `fixtures/owner-stacks/src/index.js`, `fixtures/ssr/server/index.js`, `fixtures/ssr/src/index.js`, `fixtures/ssr2/src/index.js`, `fixtures/view-transition/server/index.js`, `fixtures/view-transition/src/index.js`, `packages/dom-event-testing-library/index.js`, `packages/eslint-plugin-react-hooks/index.js`, `packages/eslint-plugin-react-hooks/npm/index.js`, `packages/eslint-plugin-react-hooks/src/index.ts`, `packages/internal-test-utils/index.js`, `packages/jest-react/index.js`, `packages/jest-react/npm/index.js`, `packages/react-art/index.js`, `packages/react-art/npm/index.js`, `packages/react-cache/index.js`, `packages/react-cache/npm/index.js`, `packages/react-debug-tools/index.js`, `packages/react-debug-tools/npm/index.js`, `packages/react-devtools-cdt-mcp/fixtures/app/index.js`, `packages/react-devtools-cdt-mcp/src/index.js`, `packages/react-devtools-extensions/src/background/index.js`, `packages/react-devtools-extensions/src/main/index.js`, `packages/react-devtools-facade/index.js`, `packages/react-devtools-shared/src/backend/index.js`, `packages/react-devtools-shared/src/backend/utils/index.js`, `packages/react-devtools-shared/src/backend/views/Highlighter/index.js`, `packages/react-devtools-shared/src/backend/views/TraceUpdates/index.js`, `packages/react-devtools-shared/src/devtools/index.js`, `packages/react-devtools-shared/src/devtools/views/Components/NativeStyleEditor/index.js`, `packages/react-devtools-shared/src/devtools/views/ErrorBoundary/index.js`, `packages/react-devtools-shared/src/hooks/__tests__/__source__/__compiled__/bundle/index.js`, `packages/react-devtools-shared/src/hooks/__tests__/__source__/__compiled__/external/fb-sources-extended/index-map/index.js`, `packages/react-devtools-shared/src/hooks/__tests__/__source__/__compiled__/external/fb-sources-extended/index.js`, `packages/react-devtools-shared/src/hooks/__tests__/__source__/__compiled__/external/index-map/index.js`, `packages/react-devtools-shared/src/hooks/__tests__/__source__/__compiled__/external/index.js`, `packages/react-devtools-shared/src/hooks/__tests__/__source__/__compiled__/external/react-sources-extended/index-map/index.js`, `packages/react-devtools-shared/src/hooks/__tests__/__source__/__compiled__/external/react-sources-extended/index.js`, `packages/react-devtools-shared/src/hooks/__tests__/__source__/__compiled__/inline/fb-sources-extended/index-map/index.js`, `packages/react-devtools-shared/src/hooks/__tests__/__source__/__compiled__/inline/fb-sources-extended/index.js`, `packages/react-devtools-shared/src/hooks/__tests__/__source__/__compiled__/inline/index-map/index.js`, `packages/react-devtools-shared/src/hooks/__tests__/__source__/__compiled__/inline/index.js`, `packages/react-devtools-shared/src/hooks/__tests__/__source__/__compiled__/inline/react-sources-extended/index-map/index.js`, `packages/react-devtools-shared/src/hooks/__tests__/__source__/__compiled__/inline/react-sources-extended/index.js`, `packages/react-devtools-shared/src/hooks/__tests__/__source__/__compiled__/no-columns/index.js`, `packages/react-devtools-shared/src/hooks/__tests__/__source__/index.js`, `packages/react-devtools-shared/src/hooks/parseHookNames/index.js`, `packages/react-devtools-shell/src/app/ActivityTree/index.js`, `packages/react-devtools-shell/src/app/DeeplyNestedComponents/index.js`, `packages/react-devtools-shell/src/app/EditableProps/index.js`, `packages/react-devtools-shell/src/app/ElementTypes/index.js`, `packages/react-devtools-shell/src/app/ErrorBoundaries/index.js`, `packages/react-devtools-shell/src/app/Hydration/index.js`, `packages/react-devtools-shell/src/app/Iframe/index.js`, `packages/react-devtools-shell/src/app/InlineWarnings/index.js`, `packages/react-devtools-shell/src/app/InspectableElements/index.js`, `packages/react-devtools-shell/src/app/PartiallyStrictApp/index.js`, `packages/react-devtools-shell/src/app/ReactNativeWeb/index.js`, `packages/react-devtools-shell/src/app/SearchableTable/index.js`, `packages/react-devtools-shell/src/app/Segments/index.js`, `packages/react-devtools-shell/src/app/SuspenseTree/index.js`, `packages/react-devtools-shell/src/app/ToDoList/index.js`, `packages/react-devtools-shell/src/app/Toggle/index.js`, `packages/react-devtools-shell/src/app/TraceUpdatesTest/index.js`, `packages/react-devtools-shell/src/app/index.js`, `packages/react-devtools-shell/src/perf-regression/apps/index.js`, `packages/react-dom/index.js`, `packages/react-dom/npm/index.js`, `packages/react-is/index.js`, `packages/react-is/npm/index.js`, `packages/react-markup/index.js`, `packages/react-markup/npm/index.js`, `packages/react-noop-renderer/index.js`, `packages/react-noop-renderer/npm/index.js`, `packages/react-reconciler/index.js`, `packages/react-reconciler/npm/index.js`, `packages/react-server-dom-esm/index.js`, `packages/react-server-dom-esm/npm/index.js`, `packages/react-server-dom-parcel/index.js`, `packages/react-server-dom-parcel/npm/index.js`, `packages/react-server-dom-turbopack/index.js`, `packages/react-server-dom-turbopack/npm/index.js`, `packages/react-server-dom-unbundled/index.js`, `packages/react-server-dom-unbundled/npm/index.js`, `packages/react-server-dom-webpack/index.js`, `packages/react-server-dom-webpack/npm/index.js`, `packages/react-server/index.js`, `packages/react-server/npm/index.js`, `packages/react-suspense-test-utils/index.js`, `packages/react-suspense-test-utils/npm/index.js`, `packages/react-test-renderer/index.js`, `packages/react-test-renderer/npm/index.js`, `packages/react/index.js`, `packages/react/npm/index.js`, `packages/scheduler/index.js`, `packages/scheduler/npm/index.js`, `packages/use-subscription/index.js`, `packages/use-subscription/npm/index.js`, `packages/use-sync-external-store/index.js`, `packages/use-sync-external-store/npm/index.js`, `packages/use-sync-external-store/npm/shim/index.js`, `packages/use-sync-external-store/shim/index.js`, `scripts/eslint-rules/index.js`, `scripts/eslint/index.js`, `scripts/prettier/index.js`, `scripts/rollup/validate/index.js`, `scripts/tasks/generate-changelog/index.js`, `scripts`）；
2. 复用上表中的注册/分派结构，实现新的后端或适配器；
3. 补对应测试与文档，再走发布流程。

- 扩展文档：`compiler/packages/babel-plugin-react-compiler/docs/passes/README.md`
- 改造成本：[未获得] 需要先确认契约稳定性与测试覆盖，本报告不估算人日。

## 6. 经验卡

[未获得] 本次没有带「可迁移规则」的条目（模型未输出 rule，或命中旧缓存）；经验卡留空，不用「要注重解耦」这类通用建议充数。

## 附录 A 证据索引与未知项

### A1. 代码证据索引

—

> 未产出洞见：off 档不发起模型请求

### A2. 外部资料

- 来源：deepwiki
- url：https://deepwiki.com/react/react
- fetched_at：2026-11-29T19:06:35Z
- sha256：`67b867aa5c28a22372f4c89740c9d8912c6ef944c7a5ad9d76554b64f17c26ed`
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

[事实] 主许可证 **MIT**；组织类型 —；治理文档：有。

[未获得] 依赖链是否存在 GPL/AGPL、模型权重与数据集许可、CLA 要求；这些必须人工或由后续数据源补齐，本报告不给出「可商用」结论。

### B2. 维护状态与风险

[事实] 贡献者 409 人，Top1 占比 10.62%；近 90 天 / 365 天提交 155 / 603 次；最近提交距今 4 天，维护状态「active」。

- Top1 贡献者占比 10.62%，决策集中度需关注

### B3. 运行与工程体系

[事实] 仓库约 7,280 个文件、38.6 MiB；本次采集 20 个源码切片（tarball `dc2abf9e7bf6cb79`）。
[事实] 语言构成：CSS 0.84%、CoffeeScript 0.16%、HTML 1.02%、JavaScript 48.44%、Rust 26.53%、Shell 0.14%、TypeScript 22.87%；硬件 vendors=[]、kernel_langs=[]。

[未获得] 构建脚本、依赖安装、测试体系、CI/CD、配置与 secret 管理未采集；本报告不能回答「能否在目标环境跑起来」。

**特征卡已知限制**：

- 证据来自 20 个源码切片的逐行扫描，未覆盖文件不计入
- issue_close_ratio_90d 需 search API，L0/L1 未调用
- cncf_or_foundation 与 Organization 的 org_type 细分需人工判定，置 null

### B4. 运行元数据与成本

| 项 | 值 |
|---|---|
| 仓库 | react/react |
| commit | `edae846a9a17442c00429f2b15375afbfa0376c9` |
| 分析基准时间 (as-of) | 2026-11-29T12:00:07Z |
| 通道 / 领域 | classic / frontend |
| 请求档位 (requested_depth) | fast |
| **实际档位** (actual_depth) | off（降级：本周配额已用满） |
| 降级原因 (reason) | weekly_quota_exhausted — 本周配额已用满 |
| 配额状态 (quota_state) | strong 0/1、fast 5/5（周起点 2026-11-23）；tokens 周 62578/2000000、月 406816/6000000（月起点 2026-11-01） |
| 快照 sha256 | `b9fca86bfedae94df9670ed201f4e044bc2af0980f2e66a7d85006df963b7ad9` |
| 成本说明 | 本次 —（未调用）；输入 0 tok / 命中 0 tok / 输出 0 tok |
| 累计 | 本周 ¥0.1383 / 62,578 tok；本月 ¥1.1686 / 406,816 tok |
| 单价 | deepseek-flash 输入未命中 ¥2/M · 缓存命中 ¥0.04/M · 输出 ¥8/M（官方中文页，核对 2026-11-03，取高峰价；低谷约为一半） |
| 口径 | 本次分析的成本（不含开发期重复调用）；账户累计见 cost；成本说明同 as-of 重跑不变（幂等优先）；两者不一致是设计，不是 bug |

**档位决策链路**：

1. L1 通道基线：classic → strong；自动链按 auto_default=fast 取更省档位 → fast（非 L4 人工 override）
2. 凭据：齐全
3. L2 周配额：fast 已用 5/5 → 降级

**上下文组装**（裁剪发生在调用之前）：

| 块 | 优先级 | 估算 token |
|---|---|---|
| featcard | 1 | — |
| readme | 2 | — |
| source_files | 4 | — |

- 丢弃：—（off 档不组装上下文，未发起任何模型请求）
- 合计 0 / 上限 120000

### B5. 特征卡摘要

- 卡文件：`data/featcards/react__react__edae846a9a17442c00429f2b15375afbfa0376c9.json`（schema 1.0）
- 入口文件：compiler/apps/playground/components/index.ts, compiler/apps/playground/hooks/index.ts, compiler/apps/playground/lib/stores/index.ts, compiler/packages/babel-plugin-react-compiler-rust/src/index.ts, compiler/packages/babel-plugin-react-compiler/src/Entrypoint/index.ts, compiler/packages/babel-plugin-react-compiler/src/HIR/index.ts, compiler/packages/babel-plugin-react-compiler/src/Inference/index.ts, compiler/packages/babel-plugin-react-compiler/src/Optimization/index.ts, compiler/packages/babel-plugin-react-compiler/src/ReactiveScopes/index.ts, compiler/packages/babel-plugin-react-compiler/src/SSA/index.ts, compiler/packages/babel-plugin-react-compiler/src/Transform/index.ts, compiler/packages/babel-plugin-react-compiler/src/TypeInference/index.ts, compiler/packages/babel-plugin-react-compiler/src/Validation/index.ts, compiler/packages/babel-plugin-react-compiler/src/index.ts, compiler/packages/eslint-plugin-react-compiler/src/index.ts, compiler/packages/react-compiler-healthcheck/src/index.ts, compiler/packages/react-compiler-runtime/src/index.ts, compiler/packages/react-forgive/server/src/compiler/index.ts, compiler/packages/react-forgive/server/src/index.ts, compiler/packages/react-mcp-server/src/compiler/index.ts, compiler/packages/react-mcp-server/src/index.ts, compiler/packages/snap/src/sprout/index.ts, fixtures/attribute-behavior/src/index.js, fixtures/concurrent/time-slicing/src/index.js, fixtures/dom/src/components/fixtures/buttons/index.js, fixtures/dom/src/components/fixtures/custom-elements/index.js, fixtures/dom/src/components/fixtures/date-inputs/index.js, fixtures/dom/src/components/fixtures/email-inputs/index.js, fixtures/dom/src/components/fixtures/error-handling/index.js, fixtures/dom/src/components/fixtures/event-pooling/index.js, fixtures/dom/src/components/fixtures/form-actions/index.js, fixtures/dom/src/components/fixtures/form-state/index.js, fixtures/dom/src/components/fixtures/fragment-refs/index.js, fixtures/dom/src/components/fixtures/hydration/index.js, fixtures/dom/src/components/fixtures/index.js, fixtures/dom/src/components/fixtures/input-change-events/index.js, fixtures/dom/src/components/fixtures/media-events/index.js, fixtures/dom/src/components/fixtures/mouse-events/index.js, fixtures/dom/src/components/fixtures/number-inputs/index.js, fixtures/dom/src/components/fixtures/password-inputs/index.js, fixtures/dom/src/components/fixtures/pointer-events/index.js, fixtures/dom/src/components/fixtures/progress/index.js, fixtures/dom/src/components/fixtures/range-inputs/index.js, fixtures/dom/src/components/fixtures/selection-events/index.js, fixtures/dom/src/components/fixtures/selects/index.js, fixtures/dom/src/components/fixtures/suspense/index.js, fixtures/dom/src/components/fixtures/text-inputs/index.js, fixtures/dom/src/components/fixtures/textareas/index.js, fixtures/dom/src/index.js, fixtures/eslint-v10/index.js, fixtures/eslint-v6/index.js, fixtures/eslint-v7/index.js, fixtures/eslint-v8/index.js, fixtures/eslint-v9/index.js, fixtures/expiration/src/index.js, fixtures/fiber-debugger/src/index.js, fixtures/fizz/src/index.js, fixtures/flight-esm/src/index.js, fixtures/flight/src/index.js, fixtures/nesting/src/index.js, fixtures/nesting/src/modern/index.js, fixtures/owner-stacks/src/index.js, fixtures/ssr/server/index.js, fixtures/ssr/src/index.js, fixtures/ssr2/src/index.js, fixtures/view-transition/server/index.js, fixtures/view-transition/src/index.js, packages/dom-event-testing-library/index.js, packages/eslint-plugin-react-hooks/index.js, packages/eslint-plugin-react-hooks/npm/index.js, packages/eslint-plugin-react-hooks/src/index.ts, packages/internal-test-utils/index.js, packages/jest-react/index.js, packages/jest-react/npm/index.js, packages/react-art/index.js, packages/react-art/npm/index.js, packages/react-cache/index.js, packages/react-cache/npm/index.js, packages/react-debug-tools/index.js, packages/react-debug-tools/npm/index.js, packages/react-devtools-cdt-mcp/fixtures/app/index.js, packages/react-devtools-cdt-mcp/src/index.js, packages/react-devtools-extensions/src/background/index.js, packages/react-devtools-extensions/src/main/index.js, packages/react-devtools-facade/index.js, packages/react-devtools-shared/src/backend/index.js, packages/react-devtools-shared/src/backend/utils/index.js, packages/react-devtools-shared/src/backend/views/Highlighter/index.js, packages/react-devtools-shared/src/backend/views/TraceUpdates/index.js, packages/react-devtools-shared/src/devtools/index.js, packages/react-devtools-shared/src/devtools/views/Components/NativeStyleEditor/index.js, packages/react-devtools-shared/src/devtools/views/ErrorBoundary/index.js, packages/react-devtools-shared/src/hooks/__tests__/__source__/__compiled__/bundle/index.js, packages/react-devtools-shared/src/hooks/__tests__/__source__/__compiled__/external/fb-sources-extended/index-map/index.js, packages/react-devtools-shared/src/hooks/__tests__/__source__/__compiled__/external/fb-sources-extended/index.js, packages/react-devtools-shared/src/hooks/__tests__/__source__/__compiled__/external/index-map/index.js, packages/react-devtools-shared/src/hooks/__tests__/__source__/__compiled__/external/index.js, packages/react-devtools-shared/src/hooks/__tests__/__source__/__compiled__/external/react-sources-extended/index-map/index.js, packages/react-devtools-shared/src/hooks/__tests__/__source__/__compiled__/external/react-sources-extended/index.js, packages/react-devtools-shared/src/hooks/__tests__/__source__/__compiled__/inline/fb-sources-extended/index-map/index.js, packages/react-devtools-shared/src/hooks/__tests__/__source__/__compiled__/inline/fb-sources-extended/index.js, packages/react-devtools-shared/src/hooks/__tests__/__source__/__compiled__/inline/index-map/index.js, packages/react-devtools-shared/src/hooks/__tests__/__source__/__compiled__/inline/index.js, packages/react-devtools-shared/src/hooks/__tests__/__source__/__compiled__/inline/react-sources-extended/index-map/index.js, packages/react-devtools-shared/src/hooks/__tests__/__source__/__compiled__/inline/react-sources-extended/index.js, packages/react-devtools-shared/src/hooks/__tests__/__source__/__compiled__/no-columns/index.js, packages/react-devtools-shared/src/hooks/__tests__/__source__/index.js, packages/react-devtools-shared/src/hooks/parseHookNames/index.js, packages/react-devtools-shell/src/app/ActivityTree/index.js, packages/react-devtools-shell/src/app/DeeplyNestedComponents/index.js, packages/react-devtools-shell/src/app/EditableProps/index.js, packages/react-devtools-shell/src/app/ElementTypes/index.js, packages/react-devtools-shell/src/app/ErrorBoundaries/index.js, packages/react-devtools-shell/src/app/Hydration/index.js, packages/react-devtools-shell/src/app/Iframe/index.js, packages/react-devtools-shell/src/app/InlineWarnings/index.js, packages/react-devtools-shell/src/app/InspectableElements/index.js, packages/react-devtools-shell/src/app/PartiallyStrictApp/index.js, packages/react-devtools-shell/src/app/ReactNativeWeb/index.js, packages/react-devtools-shell/src/app/SearchableTable/index.js, packages/react-devtools-shell/src/app/Segments/index.js, packages/react-devtools-shell/src/app/SuspenseTree/index.js, packages/react-devtools-shell/src/app/ToDoList/index.js, packages/react-devtools-shell/src/app/Toggle/index.js, packages/react-devtools-shell/src/app/TraceUpdatesTest/index.js, packages/react-devtools-shell/src/app/index.js, packages/react-devtools-shell/src/perf-regression/apps/index.js, packages/react-dom/index.js, packages/react-dom/npm/index.js, packages/react-is/index.js, packages/react-is/npm/index.js, packages/react-markup/index.js, packages/react-markup/npm/index.js, packages/react-noop-renderer/index.js, packages/react-noop-renderer/npm/index.js, packages/react-reconciler/index.js, packages/react-reconciler/npm/index.js, packages/react-server-dom-esm/index.js, packages/react-server-dom-esm/npm/index.js, packages/react-server-dom-parcel/index.js, packages/react-server-dom-parcel/npm/index.js, packages/react-server-dom-turbopack/index.js, packages/react-server-dom-turbopack/npm/index.js, packages/react-server-dom-unbundled/index.js, packages/react-server-dom-unbundled/npm/index.js, packages/react-server-dom-webpack/index.js, packages/react-server-dom-webpack/npm/index.js, packages/react-server/index.js, packages/react-server/npm/index.js, packages/react-suspense-test-utils/index.js, packages/react-suspense-test-utils/npm/index.js, packages/react-test-renderer/index.js, packages/react-test-renderer/npm/index.js, packages/react/index.js, packages/react/npm/index.js, packages/scheduler/index.js, packages/scheduler/npm/index.js, packages/use-subscription/index.js, packages/use-subscription/npm/index.js, packages/use-sync-external-store/index.js, packages/use-sync-external-store/npm/index.js, packages/use-sync-external-store/npm/shim/index.js, packages/use-sync-external-store/shim/index.js, scripts/eslint-rules/index.js, scripts/eslint/index.js, scripts/prettier/index.js, scripts/rollup/validate/index.js, scripts/tasks/generate-changelog/index.js
- 最大目录深度：11；monorepo：是
- 源码切片：20 个文件（tarball `dc2abf9e7bf6cb79`）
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
| Star / Fork | 252,923 / 51,898 |
| 被依赖 (Used by) | — |
| 贡献者 / Top1 占比 | 409 / 10.62% |
| Top10 贡献集中度 | 62.99% |
| 90 天 / 365 天提交 | 155 / 603 |
| 最近提交 / 距今天数 | 2026-11-25T17:49:58Z / 4 |
| 维护状态 | active |
| 项目年龄 / 发布数(365d) | 4,937 天 / 31 |
| 组织类型 / 许可证 | — / MIT |
| 文件数 / 体积 | 7,280 / 38.6 MiB |
| 内部模块依赖边 | 0 |

**语言构成**：CSS 0.84%、CoffeeScript 0.16%、HTML 1.02%、JavaScript 48.44%、Rust 26.53%、Shell 0.14%、TypeScript 22.87%

**模块体量 Top10**

| 模块 | 文件数 | 字节 |
|---|---|---|
| packages | 2,136 | 17,454,147 |
| compiler | 4,303 | 11,087,079 |
| fixtures | 563 | 9,052,798 |
| scripts | 198 | 1,239,495 |
| . | 27 | 1,065,702 |
| flow-typed | 11 | 375,131 |
| .github | 32 | 141,144 |
| .claude | 9 | 10,384 |
| .codesandbox | 1 | 492 |

**未获得的指标**：

- `used_by`：GitHub 无公开 API；L0 标注为未获得，不估算
