# iAi Property Tour — UI Design System

Extracted from [`property-tour-showcase.html`](../property-tour-storyboard/property-tour-showcase.html). Use this folder for tokens, components, and documentation — keep the showcase for the full interactive app.

## Open the guide

```text
file:///…/attached_assets/iai-ui-design-system/index.html
```

Or from terminal:

```bash
open attached_assets/iai-ui-design-system/index.html
```

## Folder layout

| Path | Purpose |
|------|---------|
| `tokens/tokens.css` | All CSS custom properties (`--iai-*`) + legacy aliases |
| `tokens/tokens.json` | JSON tokens for Figma / Style Dictionary |
| `tokens/TOKENS.md` | Human-readable token reference |
| `components/components.css` | Prefixed component styles (`iai-`) |
| `components/COMPONENTS.md` | Component API & usage |
| `components/snippets/*.html` | Copy-paste HTML per component |
| `index.html` | Living style guide (visual catalog) |

## Quick start

```html
<link rel="stylesheet" href="iai-ui-design-system/tokens/tokens.css">
<link rel="stylesheet" href="iai-ui-design-system/components/components.css">
<body class="iai-reset">
  <header class="iai-topbar">…</header>
</body>
```

## Design principles

1. **Dark canvas** — `#060608` background; content floats on photography.
2. **Gold accent only** — `#c9a96e` for brand, progress, active controls.
3. **Display serif** — Playfair for prices and property names; Inter for everything else.
4. **Glass on photo** — pills and bars use blur + low-opacity fills.
5. **Motion** — marquee + Ken Burns + swipe hints; disable via `prefers-reduced-motion`.

## Related apps

- **Showcase (full UX):** `../property-tour-storyboard/property-tour-showcase.html`
- **Video preview:** `../property-tour-storyboard/property-tour-animated.html`

## Versioning

- **1.0.0** — Initial extract from showcase (June 2026)
