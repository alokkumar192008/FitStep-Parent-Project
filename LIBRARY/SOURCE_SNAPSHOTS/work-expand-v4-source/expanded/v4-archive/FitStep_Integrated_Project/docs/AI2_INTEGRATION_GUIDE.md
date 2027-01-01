# FitStep — AI 2 Independent Module Coordination & Integration Guide

## Single-Source-of-Truth Rules
1. **One Room Database:** AI 2 modules MUST NOT create a second `RoomDatabase`. Consume existing DAOs/repositories via `FitStepApplication` or request an explicit additive `Migration(n, n+1)` in `FitStepMigrations.kt`.
2. **One Bridge (`FitStepJsBridge`):** Register custom module actions via `Ai2IntegrationRegistry.registerActionHandler(Ai2BridgeActionHandler)` with a unique namespace prefix (e.g., `ai2_module.`). Do not inject additional `@JavascriptInterface` globals into `WebView`.
3. **One Design System:** Reuse `assets/design/tokens.css` variables (`--fs-*`) and `.fs-*` component classes. Do not ship competing CSS frameworks or hardcoded colors.
4. **One Navigation Host:** Register UI routes via `Ai2IntegrationRegistry.registerModule(Ai2UiModuleDescriptor)` targeting existing bottom navigation (`nav_home`, `nav_analytics`, `nav_anatomy`, `nav_more`) or secondary `mod_*` panels.
5. **Conflict Resolution:** Where AI 2 delivers richer UI components for Priority A modules (Activity, Running, Sleep, Hydration, Nutrition), replace or compose the corresponding `<section id="mod_*">` view inside `assets/index.html` while keeping the canonical `window.FitStepClient.invoke(...)` action signatures unchanged.
