# N.U GUI language architecture

**Implemented in:** Hardware Intelligence GUI prototype 0.2
**Default:** English (en) on every fresh launch.

## Language order and labels
1. 🇬🇧 English — en (default)
2. 🇨🇳 Chinese, Simplified — zh
3. 🇮🇳 Hindi — hi
4. 🇪🇸 Spanish — es
5. 🇵🇹 Portuguese — pt
6. 🇫🇷 French — fr
7. 🇮🇷 Persian — fa
8. 🇸🇦 Arabic — ar

## Implementation principles
- All UI strings are bundled as local PowerShell hashtables in the GUI script.
- Selecting a language swaps already-loaded strings; no network, translation API, model, or translation processing is used.
- English is selected at startup. The user can switch languages from the top-right selector.
- Persian and Arabic enable right-to-left form layout; the other languages use left-to-right layout.
- Flag emoji are decorative identifiers, not a country restriction. Some older Windows 7 fonts cannot render flag emoji; in that case the language name remains visible. A future release can bundle small local flag images for consistent display.
- Language selection currently lasts for the current application session. Persistent preferences can be added later without changing the translation dictionary format.
- Hardware reports remain data output and are not translated in this GUI pass; the application UI labels, instructions, status and help strings are localized.

## Adding a language
1. Add a two-letter locale key and all required string keys to the language dictionary.
2. Add the visible language label to the selector in the same order as the locale-code array.
3. Add a manual UI review for text clipping, glyph coverage, and RTL/LTR layout.
4. Keep strings local and deterministic; do not add runtime machine translation as a dependency.

## Validation still required
Test all eight locales on Windows 7 SP1 x86/x64 and a modern Windows version. Check font fallback, flag rendering, control clipping, Arabic/Persian right-to-left alignment, and long translations. This is code-complete as a prototype, not yet runtime-verified.