# iAi Property Tour — Components Guide

All components use the `iai-` prefix. Import:

```html
<link rel="stylesheet" href="../tokens/tokens.css">
<link rel="stylesheet" href="components.css">
```

HTML snippets live in `snippets/`.

---

## 1. Topbar

**Purpose:** Global chrome — brand, view toggle, edit/play actions.

| Element | Class | Notes |
|---------|-------|-------|
| Container | `.iai-topbar` | Flex, blur backdrop |
| Brand | `.iai-brand` | Playfair, gold |
| Segmented control | `.iai-seg` + `.iai-seg__btn` | `aria-pressed` on active |
| Button | `.iai-btn` | Default ghost |
| Primary CTA | `.iai-btn.iai-btn--primary` | Gold fill |

→ `snippets/topbar.html`

---

## 2. Edit drawer (top)

**Purpose:** Collapsible config — tabs for Layout, Text, Timing, Workflow.

| Element | Class | Notes |
|---------|-------|-------|
| Shell | `.iai-edit-top` | Panel background |
| Tab list | `.iai-tabs` | Uppercase labels |
| Tab | `.iai-tabs__btn.is-active` | Gold underline |
| Panel | `.iai-panel.is-active` | Grid of fields |
| Field | `.iai-field` | Label + control |
| Input | `.iai-input`, `.iai-select`, `.iai-textarea` | Dark fill |
| Grids | `.iai-grid-2`, `.iai-grid-3` | Form layout |
| Mock status | `.iai-mock-status` | Dashed gold box |

→ `snippets/edit-drawer-top.html`

---

## 3. Device stage

**Purpose:** Preview frame for phone or desktop aspect.

| Variant | Class | Dimensions |
|---------|-------|------------|
| Phone | `.iai-stage.iai-stage--phone` | 402×874, r48 |
| Desktop | `.iai-stage.iai-stage--desktop` | 16:9 wide, r16 |

Children: progress bar, scene counter, slides, swipe hints, examples bar.

→ `snippets/stage.html`

---

## 4. Progress bar

| Element | Class |
|---------|-------|
| Track | `.iai-progress` |
| Fill | `.iai-progress__fill` (set `width` via JS) |

Gradient: gold → white (`--iai-gradient-progress`).

---

## 5. Scene counter

`.iai-scene-num` — e.g. `01 / 06`, top-right, muted caps.

---

## 6. Swipe hints

**Purpose:** Onboarding overlay; bounce + fade until dismissed.

| Element | Class |
|---------|-------|
| Overlay | `.iai-swipe-hints` / `.is-hidden` |
| Hint | `.iai-swipe-hint`, `.iai-swipe-hint--left`, `--right` |

→ `snippets/swipe-hints.html`

---

## 7. Tour content

| Component | Class | Description |
|-----------|-------|-------------|
| Badge | `.iai-badge` | White chip, uppercase |
| Title | `.iai-title` | Playfair display |
| Marquee | `.iai-marquee-wrap` > `.iai-marquee` | Duplicate spans for loop |
| Spec pill | `.iai-pill` | Glass pill |
| Gold rule | `.iai-gold-rule` | Luxury divider |
| Scrim | `.iai-slide-scrim` | Bottom-weighted gradient |

→ `snippets/tour-content.html`

---

## 8. Layout templates

Apply modifier on stage wrapper:

| Layout | Class | Character |
|--------|-------|-----------|
| Classic | `.iai-layout-classic` | Bottom-aligned stack |
| Magazine | `.iai-layout-magazine` | Centered editorial |
| Luxury | `.iai-layout-luxury` | Uppercase title + gold rule |

Full layouts (split, listing) remain in showcase; extend `components.css` as needed.

---

## 9. Examples bar

Floating pill nav over stage bottom.

`.iai-examples` > `.iai-examples__btn.is-active`

→ `snippets/examples-bar.html`

---

## 10. Edit drawer (bottom)

**Purpose:** Resizable filmstrip of slide thumbnails.

| Element | Class | Behavior |
|---------|-------|----------|
| Shell | `.iai-edit-bottom` | Height from `--iai-edit-bottom-h` |
| Resize | `.iai-resize-handle` | `ns-resize`, drag to set CSS var |
| Strip | `.iai-filmstrip` | Horizontal scroll |
| Thumb | `.iai-thumb.is-active` | 9:16, gold border |
| Credit | `.iai-credit` | Pexels attribution |

→ `snippets/edit-drawer-bottom.html`

---

## Accessibility checklist

- Segmented controls: `role="group"`, `aria-pressed` on buttons
- Tabs: `role="tablist"` / `role="tabpanel"` (wire in app JS)
- Stage: `tabindex="0"`, keyboard arrows for slides
- Reduced motion: tokens disable infinite animations

---

## Mapping from showcase (legacy classes)

| Showcase | Design system |
|----------|----------------|
| `.topbar` | `.iai-topbar` |
| `.seg` | `.iai-seg` |
| `.btn` | `.iai-btn` |
| `.edit-top` | `.iai-edit-top` |
| `.filmstrip .thumb` | `.iai-filmstrip .iai-thumb` |
| `.badge` | `.iai-badge` |
| `.title-main` | `.iai-title` |

Migrate by importing `tokens.css` + `components.css` and replacing class names, or keep legacy aliases in tokens only.
