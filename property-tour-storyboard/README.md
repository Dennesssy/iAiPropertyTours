# Property Tour Storyboard — 30s Luxury Listing

## Deliverables

| File | Purpose |
|---|---|
| [`../iai-ui-design-system/`](../iai-ui-design-system/) | **UI tokens + components** — CSS/JSON tokens, style guide, HTML snippets |
| `storyboard.html` | Visual storyboard with all 5 shots, A/B variants, platform adaptations, production notes |
| `CREATOR_BRIEF.md` | Print-ready brief for the person filming |
| `property-tour-showcase.html` | **Main demo** — Pexels photos, 6 layout examples, phone/desktop toggle, edit workspace |
| `property-tour-animated.html` | Browser preview: rendered MP4 (default) or interactive slideshow (`#slides`) |
| `property-tour-30s-improved.mp4` | 30s vertical tour with Ken Burns, warm grade, and burned-in captions |
| `render_property_tour.py` | Rebuild the improved MP4 from `images/` (requires `.venv` + Pillow) |
| `images/` | Directory for generated property images (run `scripts/gen_property_images.py` when API quota resets) |

---

## 30s Video Structure

```
Timeline: [0:00-0:06] → [0:06-0:12] → [0:12-0:18] → [0:18-0:24] → [0:24-0:30]
Shots:     HOOK       EXTERIOR    KITCHEN     BEDROOM     CTA/POOL
Triggers:  Surprise    Specs       Luxury      Emotional   Urgency
```

**Total: 5 shots × 6s each = 30 seconds**

---

## Shot Summary

### Shot 1 — HOOK (0:00–0:06)
Golden hour drone reveal from infinity pool → full villa facade
VO: "This is not a house. This is a lifestyle."
On-screen: `$4.2M · Oceanfront · Now Listed`

### Shot 2 — EXTERIOR (0:06–0:12)
Handheld walk along glass facade → full-body scale reveal
VO: "3 bedrooms, 4,200 sq ft of pure glass and steel — right on the water."
On-screen: `4,200 sq ft · 3 Bed · 4 Bath`

### Shot 3 — KITCHEN (0:12–0:18)
Wide→medium pan on chef's kitchen → wine fridge reveal
VO: "The chef's kitchen alone has a marble island that seats 8, wine storage for 300 bottles."
On-screen: `Wine Storage · 300 Bottles`

### Shot 4 — MASTER SUITE (0:18–0:24)
Dolly in → window pan to ocean view at golden hour
VO: "And the primary suite? Wake up to this every single morning."
On-screen: `Ocean View · Primary Suite`

### Shot 5 — CTA (0:24–0:30)
Drone circle at sunset → infinity pool → lens flare close-up
VO: "Your new address. DM me to tour — this one won't last."
On-screen: `@yourname · DM to Tour · $4.2M`

---

## How to Use

### 1. View the Storyboard
Open `storyboard.html` in a browser — it's the full visual plan.

### 2. View the Showcase (recommended)
Open `property-tour-showcase.html` — six tour examples with unique layouts, swipe hints, marquee text, iPhone 17 Pro / desktop toggle, and **Edit** mode (filmstrip + workflow mocks). Paste a [Pexels API key](https://www.pexels.com/api/) in Edit → Layout, or run `PEXELS_API_KEY=… python3 scripts/fetch_pexels.py`.

### 3. View the Animated Preview
Open `property-tour-animated.html` in a browser — it auto-plays and loops. Screen record it for a quick preview.

### 3. Film
Follow `CREATOR_BRIEF.md` shot by shot. Total on-location time: ~20–25 min.

### 4. Edit
- Import clips → reframe to 9:16
- Warm color grade (lift shadows toward gold/amber)
- Burn-in captions for every VO line
- Add trending luxury audio under track
- Export: MP4 H.264, 1080×1920

---

## A/B Testing Hooks

| Variant | Hook | Type |
|---|---|---|
| A | "Stop scrolling if you're looking for oceanfront luxury." | Stop-scrolling |
| B | "$4.2 million. And it's got infinity pool views you won't believe." | Number hook |
| C | "What most people don't know about this listing..." | Secret reveal |

Run each hook for 7–14 days, pick the winner by 3-sec retention rate.

---

## Platform Targets

| Platform | Duration | Edit |
|---|---|---|
| TikTok | 21–34s | Fastest cuts, large text, loop ending |
| Instagram Reels | 30–60s | Add proof beat, "save this" cue |
| YouTube Shorts | 30–60s | Add neighborhood context, subscribe CTA |
| Facebook Reels | 15–30s | Emphasize price/sqft |

---

## Content Series (Optional)

Extend into a 3-video series:
1. **Part 1 — The Problem:** "Everyone says waterfront is dead. Wrong." (15s)
2. **Part 2 — The Discovery:** "I almost walked past it until..." (20s)
3. **Part 3 — The Result:** Full tour + CTA (this video, 30s)
