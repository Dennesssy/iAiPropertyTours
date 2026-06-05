# iAi Property Tour — UI Tokens Guide

Design tokens extracted from `property-tour-showcase.html`. Use CSS variables for web; `tokens.json` for tooling (Figma Tokens, Style Dictionary, etc.).

## Quick import

```html
<link rel="stylesheet" href="tokens/tokens.css">
```

## Color

| Token | CSS variable | Value | Usage |
|-------|----------------|-------|--------|
| Gold (brand) | `--iai-color-gold` | `#c9a96e` | CTAs, active states, progress fill, accents |
| Background | `--iai-color-bg` | `#060608` | App shell |
| Panel | `--iai-color-panel` | `#111116` | Edit drawers |
| Text primary | `--iai-color-text` | `#f4f0ea` | Body copy on dark |
| Text muted | `--iai-color-muted` | `rgba(255,255,255,0.55)` | Labels, inactive tabs |
| Border | `--iai-color-line` | `rgba(255,255,255,0.1)` | Dividers, inputs, frames |

### Semantic pairs

- **On dark:** `--iai-color-text` + `--iai-color-muted`
- **On gold button:** `--iai-color-gold` bg + `--iai-color-text-inverse` text
- **On badge:** `--iai-color-badge-bg` + `--iai-color-text-inverse`

## Typography

| Role | Family | Sizes | Weight |
|------|--------|-------|--------|
| UI / forms | `Inter` (`--iai-font-sans`) | 9–15px | 400–700 |
| Display / titles | `Playfair Display` (`--iai-font-display`) | 26–64px | 500–700 |

### Scale

| Token | Size | Typical use |
|-------|------|-------------|
| `--iai-text-xs` | 9px | Shot badge |
| `--iai-text-2xs` | 10px | Scene counter, example pills |
| `--iai-text-sm` | 11px | Form labels, stat cells |
| `--iai-text-base` | 12px | Buttons, marquee, inputs |
| `--iai-text-md` | 13px | Captions |
| `--iai-text-lg` | 15px | Brand wordmark |
| `--iai-text-4xl` | 38px | Magazine layout title |
| `--iai-text-6xl` | 52px | Listing price |

### Letter-spacing

- Badges / scene num: `--iai-tracking-badge` (0.14em)
- Tab labels: `--iai-tracking-wide` (0.06em)
- Swipe hint: `--iai-tracking-widest` (0.12em)
- Luxury titles: `--iai-tracking-wider` (0.08em)

## Spacing

4px base grid: `--iai-space-1` (4px) through `--iai-space-11` (36px).

Common compositions:

- Topbar padding: `10px 16px` → `--iai-space-4` `--iai-space-7`
- Slide body: `28px 24px 36px` → `--iai-space-10` `--iai-space-9` `--iai-space-11`
- Form grid gap: `--iai-space-4` (10px)

## Radius

| Token | Value | Use |
|-------|-------|-----|
| `--iai-radius-sm` | 4px | Badge |
| `--iai-radius-md` | 6px | Inputs, mock status |
| `--iai-radius-lg` | 8px | Buttons, thumbs |
| `--iai-radius-xl` | 16px | Desktop stage |
| `--iai-radius-phone` | 48px | Phone stage |
| `--iai-radius-pill` | 100px | Seg control, pills, examples bar |

## Layout / viewports

| Device | Width | Height | Token prefix |
|--------|-------|--------|--------------|
| iPhone 17 Pro (logical) | 402px | 874px | `--iai-phone-*` |
| Desktop wide | min(1100px, 92vw) | 16:9 | `--iai-desktop-*` |

Edit workspace:

- Top drawer height: `--iai-edit-top-h` (220px)
- Bottom filmstrip default: `--iai-edit-bottom-h` (140px), resizable 80px–45vh

## Motion

| Token | Duration | Use |
|-------|----------|-----|
| `--iai-duration-instant` | 0.1s | Progress bar width |
| `--iai-duration-fast` | 0.15s | Hover, thumb active |
| `--iai-duration-normal` | 0.35s | Stage size toggle |
| `--iai-duration-slide` | 0.55s | Slide crossfade |
| `--iai-duration-marquee` | 18s | Ticker loop |
| `--iai-duration-kenburns` | 6s | Background zoom |
| `--iai-ease-standard` | cubic-bezier(0.22, 1, 0.36, 1) | UI transitions |

Respect `prefers-reduced-motion`: marquee and hint animations zero out in `tokens.css`.

## Elevation & effects

- **Stage shadow:** `--iai-shadow-stage`
- **Title on photo:** `--iai-shadow-title`
- **Blur:** topbar 12px, pill 8px, examples bar 10px
- **Slide scrim:** `--iai-scrim-slide` (gradient)

## Z-index stack

```
50  topbar
30  swipe hints
25  examples bar
20  progress / scene number
```

## Legacy aliases

Showcase HTML uses short names (`--gold`, `--panel`, etc.). These map to `--iai-*` in `tokens.css` for backward compatibility.
