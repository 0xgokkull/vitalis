# Themes

Vitalis ships two base themes (Light, Dark, plus "Match device") and six character themes inspired by Marvel's *Avengers: Doomsday*. Every theme is a block of CSS variables under `html[data-theme="<id>"]` in `src/app/globals.css`, plus one entry in `src/lib/themes.ts`.

All artwork in the repo is original: CSS/SVG patterns and simple silhouette emblems. Official Marvel art is copyrighted and is not bundled, scraped or hotlinked. Drop licensed files into `public/themes/<id>/` (see "Assets" below) and they replace the placeholders automatically.

Body text stays in Figtree in every theme for readability. Only headings and big figures change face.

---

## Thor: storm

- **Mood:** a thunderhead over Asgard. Heavy, regal, electric.
- **Palette:** storm navy `#0a1020` background, slate surfaces, electric blue `#4da3ff` primary, silver `#9fc3ff` secondary, gold `#f2c14e` accent, cape red `#ef5b60` for heart and errors.
- **Typography:** Cinzel, a classical capital-letter serif that reads as carved stone.
- **Motifs:** faint lightning bolts tiled across the background; a strip of gold rune-like strokes along the top edge of every card.
- **Iconography:** Mjolnir (a squared hammer head on a strapped handle) as the logo mark and placeholder art.
- **Motion:** switching to Thor fires a lightning flash; loading skeletons flicker like sheet lightning.
- **Microcopy:** greeting "Hail".

## Loki: Sacred Timeline

- **Mood:** the TVA's retro bureaucracy meets the god of mischief. Elegant and slightly unstable.
- **Palette:** near-black green `#07120d`, emerald `#2fd08a` primary, gold `#e9c46a`, TVA orange `#ff8a3d` for warnings and heart.
- **Typography:** Marcellus, a flared Roman serif with a theatrical tilt.
- **Motifs:** branching timeline lines tiled across the background (one line forking into many); a forked "branch" strip on the top edge of every card.
- **Iconography:** a horned helmet silhouette.
- **Motion:** on switch, a branching timeline grows across the screen from left to right; card headings glitch and flicker briefly on hover; loading skeletons glitch.
- **Microcopy:** greeting "Glorious purpose".

## Iron Man: HUD

- **Mood:** the inside of the helmet. Precise, technical, glowing.
- **Palette:** dark gunmetal `#0d0d10`, hot-rod red `#ff4a4a` for heart, gold `#f2b233` primary, arc-reactor cyan `#67e0ff` for breathing and all glow.
- **Typography:** Orbitron, a wide geometric display face that suits HUD readouts.
- **Motifs:** a hex-grid background; cards with tighter corners, thin cyan HUD corner brackets and a soft outer glow; chart and ring strokes get a cyan glow, as if lit by the arc reactor.
- **Iconography:** an original chest reactor: a screwed steel casing, a notched bezel, twelve wound copper coils with cyan light between them, a gold collar, and a layered glowing core under a glass lens with a moving glare.
- **Motion:** on switch, an arc-reactor pulse expands from the centre; loading skeletons pulse with a cyan glow.
- **Microcopy:** greeting "Welcome back".

## Captain America: dawn

- **Mood:** first light over the city. Steady, bright, heroic.
- **Palette:** deep navy `#08102a`, bright blue `#5b8cff` primary, signal red `#ff5a64` accent and heart, white and silver, gold `#ffc94a` for warnings.
- **Typography:** Oswald, a tall condensed sans with a poster feel.
- **Motifs:** faint stars over diagonal red stripes; a short red, white and blue bar on top of each card.
- **Iconography:** an original round shield, drawn as a domed 3D object that slowly tilts to show its rim thickness, with a moving highlight: a silver rim, a navy band with a ring of white stars, a brushed-steel centre engraved with a sunburst, and a raised red star edged in silver. It is not the film shield's ring pattern.
- **Motion:** in the banner, the shield drops in and lands with a shockwave and dust, silver wings unfold, light sweeps across the shield and the star glints. Switching to the theme sweeps a band of light across the screen.
- **Microcopy:** greeting "At ease".

## Doctor Doom: Latveria

- **Mood:** a throne room. Cold iron, a heavy cloak, sorcery.
- **Palette:** black-green `#0a0d0b`, steel grey surfaces, sorcerous green `#3ddc84` primary, steel `#a3aea8` secondary, regal gold `#d9b44a`, blood red `#ef6a62` for heart.
- **Typography:** Pirata One, a gothic blackletter, for headings. Figures use Cinzel so numbers stay readable.
- **Motifs:** vertical cloak folds with a green glow rising from below; cards in steel with a green inner glow.
- **Iconography:** an original hooded sorcerer facing the viewer, rendered realistically: a cowl draped over the head (rounded crown, soft off-centre peak, wide at the temples) in dark woven olive cloth, with a deep brow shadow over the face and two narrow glowing eyes. One armoured steel hand is raised, palm out, releasing green power with crackling lightning, and its light spills onto the cloak. There is no mask or chest clasp.
- **Figure brief:** a tall peaked hood whose opening is lost in shadow, with two narrow green eyes glowing inside it. A heavy cloak of dark, desaturated woven cloth falls in soft folds from broad shoulders. Only the hood's edge catches the light, and a face is just visible in the shadow, lit faintly from below by a green orb cupped in both hands. Light comes from the upper left; green light from the orb catches the cloak from below.
- **Motion:** on switch, a green glow rises from the bottom of the screen; loading skeletons pulse green.
- **Microcopy:** greeting "Doom greets you".

## Spider-Man: comic

- **Mood:** a comic page at night over Queens. Bold, bright, kinetic.
- **Palette:** ink navy `#0b0f1e`, red `#e62429` accent, blue `#4a86ff` primary, comic yellow `#ffd23f` for warnings.
- **Typography:** Bangers, a hand-lettered comic face.
- **Motifs:** a web pattern over halftone dots in the background; a scalloped web-line strip on top of each card; cards with a hard offset "comic panel" shadow in red.
- **Iconography:** a spider silhouette.
- **Motion:** on switch, a web shoots out from the top-left corner; loading skeletons twitch.
- **Microcopy:** greeting "Hey".

---

## Accessibility

- Text tokens (`--ink`, `--ink-2`, `--muted`) meet WCAG AA (4.5:1) on `--bg`, `--surface` and `--surface-2` in every character theme. Run `node scripts/check-contrast.mjs` after changing any colour.
- All motion sits behind `prefers-reduced-motion: no-preference`.
- Background patterns and art are decorative and sit behind content at low opacity.

## Assets (optional, per theme)

Put licensed files in `public/themes/<id>/`, where `<id>` is `thor`, `loki`, `ironman`, `captain`, `doom` or `spiderman`.

| File | Used for | Size | Format |
|---|---|---|---|
| `hero.webp` | Banner art across the top of the page (fades out downward) and the picker thumbnail | 1920 × 1080, dark scene, subject slightly right of centre, under 250 KB | WebP |
| `hero.svg` | Built-in animated scene (original, generated by `python3 scripts/gen-theme-art.py`). Shown when there's no `hero.webp` | 1600 × 900 viewBox | SVG with CSS animation |
| `logo.svg` | Iron Man, Captain America and Doctor Doom only: full-colour animated header logo (generated) | 512 × 512 viewBox | SVG with CSS animation |
| `bg.webp` | Optional full-page texture, drawn over the built-in pattern | 1920 × 1080, dark and low contrast, under 250 KB | WebP |
| `icon.svg` | Logo mark (used as a mask, so only its shape matters) and the placeholder art | 512 × 512 viewBox, solid shapes | SVG |

Until `hero.webp` exists, the built-in animated `hero.svg` shows (it holds still under reduced motion). Until `bg.webp` exists, the built-in CSS pattern shows on its own.

## Adding a theme

1. Add an entry to `THEMES` in `src/lib/themes.ts`.
2. Copy one character block in `src/app/globals.css`, change the selector and the colours, and add the id to the shared selector list at the top of that section.
3. If it needs a new heading font, add it in `src/app/layout.tsx` with `preload: false`.
4. Add `public/themes/<id>/icon.svg`.
5. Run `node scripts/check-contrast.mjs`.
