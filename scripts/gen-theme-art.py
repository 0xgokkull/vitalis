# Generates the original animated scene art in public/themes/<id>/hero.svg.
# Run: python3 scripts/gen-theme-art.py   (deterministic: fixed seeds)
import math
import random
from pathlib import Path

W, H = 1600, 900
OUT = Path(__file__).resolve().parent.parent / "public" / "themes"


def f(v):
    return f"{v:.0f}"


def svg(title, style, defs, body, still=""):
    # Under reduced motion every animation stops; `still` sets the final frame for things that draw in.
    rm = "@media (prefers-reduced-motion:reduce){*{animation:none!important}" + still + "}"
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" preserveAspectRatio="xMidYMid slice">'
        f"<title>{title}</title><style>{style}{rm}</style><defs>{defs}</defs>{body}</svg>\n"
    )


def bolt(r, x0, y0, x1, y1, disp, depth, branches):
    """Midpoint-displacement lightning; side branches are collected into `branches`."""
    if depth == 0:
        return [(x0, y0), (x1, y1)]
    mx = (x0 + x1) / 2 + r.uniform(-disp, disp)
    my = (y0 + y1) / 2 + r.uniform(-disp / 3, disp / 3)
    if depth >= 3 and r.random() < 0.35:
        a = math.atan2(y1 - y0, x1 - x0) + r.choice([-1, 1]) * r.uniform(0.5, 0.9)
        ln = math.hypot(x1 - x0, y1 - y0) * 0.45
        branches.append(bolt(r, mx, my, mx + ln * math.cos(a), my + ln * math.sin(a), disp / 2, depth - 2, []))
    left = bolt(r, x0, y0, mx, my, disp / 2, depth - 1, branches)
    return left[:-1] + bolt(r, mx, my, x1, y1, disp / 2, depth - 1, branches)


def pts(p):
    return " ".join(f"{f(x)},{f(y)}" for x, y in p)


def cloud_layer(r, n, y0, y1, color, op, cls):
    out = []
    for _ in range(n):
        cx, cy = r.uniform(-100, W + 100), r.uniform(y0, y1)
        out.append(f'<ellipse cx="{f(cx)}" cy="{f(cy)}" rx="{f(r.uniform(180, 380))}" ry="{f(r.uniform(50, 110))}" fill="url(#cl)" opacity="{r.uniform(op * 0.6, op):.2f}"/>')
    return f'<g class="{cls}">' + "".join(out) + "</g>"


def windows(r, x, y, w, h, color, classes, density=0.35, size=(6, 9)):
    out = []
    gx, gy = size[0] + 8, size[1] + 10
    for wx in range(int(x + 8), int(x + w - size[0] - 4), gx):
        for wy in range(int(y + 12), int(y + h - size[1]), gy):
            if r.random() < density:
                out.append(f'<rect class="{r.choice(classes)}" x="{wx}" y="{wy}" width="{size[0]}" height="{size[1]}" fill="{color}"/>')
    return "".join(out)


# ─────────────── THOR: storm over Asgard ───────────────
def thor():
    r = random.Random(7)
    hx, hy = 1010, 400  # hammer centre
    style = """
.d1{animation:drift 70s linear infinite alternate}.d2{animation:drift 50s linear infinite alternate-reverse}
.flash{animation:flash 6s infinite;opacity:0}.f2{animation-delay:2.1s}.f3{animation-delay:4.2s}
.sky{animation:skyflash 6s infinite;opacity:0}
.rain{animation:rain .9s linear infinite}
.hammer{animation:hover 5s ease-in-out infinite}
.runes{animation:spin 60s linear infinite;transform-origin:1010px 400px}
.halo{animation:halo 3s ease-in-out infinite;transform-origin:1010px 400px}
.w1{animation:tw 4s infinite}.w2{animation:tw 5.5s 1s infinite}.w3{opacity:.9}
@keyframes drift{to{transform:translateX(-160px)}}
@keyframes flash{0%,100%{opacity:0}1.5%{opacity:1}3%{opacity:.1}4.5%{opacity:.85}8%{opacity:0}}
@keyframes skyflash{0%,100%{opacity:0}1.5%{opacity:.35}4.5%{opacity:.25}9%{opacity:0}}
@keyframes rain{to{transform:translate(-40px,120px)}}
@keyframes hover{50%{transform:translateY(-16px)}}
@keyframes spin{to{transform:rotate(360deg)}}
@keyframes halo{50%{opacity:.65;transform:scale(1.06)}}
@keyframes tw{50%{opacity:.3}}"""
    defs = f"""
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#03060d"/><stop offset=".55" stop-color="#0c1730"/><stop offset="1" stop-color="#1a2c55"/></linearGradient>
<radialGradient id="cl"><stop offset="0" stop-color="#3a4f80"/><stop offset=".6" stop-color="#22325a" stop-opacity=".6"/><stop offset="1" stop-color="#22325a" stop-opacity="0"/></radialGradient>
<radialGradient id="glow"><stop offset="0" stop-color="#9fd0ff" stop-opacity=".75"/><stop offset=".35" stop-color="#4da3ff" stop-opacity=".35"/><stop offset="1" stop-color="#4da3ff" stop-opacity="0"/></radialGradient>
<linearGradient id="steel" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e6eef9"/><stop offset=".45" stop-color="#9aabc6"/><stop offset="1" stop-color="#4d5c7a"/></linearGradient>
<linearGradient id="side" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#5d6c8a"/><stop offset="1" stop-color="#8b9bb8"/></linearGradient>
<linearGradient id="grip" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#3b2516"/><stop offset=".5" stop-color="#7a5235"/><stop offset="1" stop-color="#3b2516"/></linearGradient>
<filter id="bl" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="6"/></filter>
<pattern id="rp" width="40" height="120" patternUnits="userSpaceOnUse"><path d="M30 0 22 26" stroke="#9fc3ff" stroke-opacity=".22" stroke-width="1.2"/><path d="M12 60 6 80" stroke="#9fc3ff" stroke-opacity=".14"/></pattern>"""
    body = ['<rect width="1600" height="900" fill="url(#sky)"/>', '<rect class="sky" width="1600" height="900" fill="#bcdcff"/>']
    body.append(cloud_layer(r, 14, -40, 260, "", 0.9, "d1"))
    # Lightning: forked bolts from the clouds to the hammer, flashing in turn.
    for i, (sx, sy) in enumerate([(780, -20), (1300, -20), (1120, -30)]):
        br = []
        main = bolt(r, sx, sy, hx + r.uniform(-30, 30), hy - 60, 120, 6, br)
        paths = [main] + br
        g = "".join(f'<polyline points="{pts(p)}"/>' for p in paths)
        cls = ["flash", "flash f2", "flash f3"][i]
        body.append(
            f'<g class="{cls}" fill="none" stroke-linejoin="round" stroke-linecap="round">'
            f'<g stroke="#4da3ff" stroke-width="12" filter="url(#bl)">{g}</g><g stroke="#f4f9ff" stroke-width="3">{g}</g></g>'
        )
    body.append(cloud_layer(r, 10, 120, 360, "", 0.7, "d2"))
    # Asgard: spired towers along the horizon, gold windows.
    city = []
    x = -20
    while x < W + 20:
        w = r.uniform(50, 120)
        h = r.uniform(140, 330) * (1.25 if 300 < x < 1300 else 1)
        top = H - h
        city.append(f'<path d="M{f(x)} {H}V{f(top + 30)}L{f(x + w / 2)} {f(top - r.uniform(40, 120))}L{f(x + w)} {f(top + 30)}V{H}Z"/>')
        city.append(windows(r, x + 4, top + 40, w - 8, h - 50, "#f2c14e", ["w1", "w2", "w3"], 0.16, (4, 8)))
        x += w + r.uniform(-10, 20)
    body.append('<g fill="#060b18">' + "".join(city) + "</g>")
    body.append('<rect x="0" y="780" width="1600" height="120" fill="#04070f" opacity=".7"/>')
    body.append('<g opacity=".9"><rect class="rain" x="-100" y="-240" width="1900" height="1260" fill="url(#rp)"/></g>')
    # Rune ring around the hammer.
    runes = []
    for i in range(36):
        a = i * 10
        g = r.choice(["M0 -10v20M0 -6l6 -4", "M-5 -10l5 20 5-20", "M0 -10v20l6 -6-6-6", "M-5 10V-10l10 10", "M0 -10v20M-6 0h12", "M-5 -10l10 20M5 -10l-10 20"])
        runes.append(f'<path d="{g}" transform="rotate({a} {hx} {hy}) translate({hx} {hy - 250})"/>')
    body.append(f'<g class="runes" fill="none" stroke="#f2c14e" stroke-opacity=".55" stroke-width="2.2" stroke-linecap="round">{"".join(runes)}<circle cx="{hx}" cy="{hy}" r="226" stroke-opacity=".25"/><circle cx="{hx}" cy="{hy}" r="274" stroke-opacity=".2"/></g>')
    body.append(f'<circle class="halo" cx="{hx}" cy="{hy}" r="330" fill="url(#glow)"/>')
    # The hammer: bevelled steel head, knotwork, wrapped grip, strap.
    body.append(
        f'<g class="hammer"><g transform="translate({hx - 170} {hy - 190})">'
        '<path d="M14 22h312l14 14v132l-14 14H14L0 168V36Z" fill="url(#steel)"/>'
        '<path d="M0 36 14 22v160L0 168Z M340 36 326 22v160l14-14Z" fill="url(#side)"/>'
        '<path d="M40 58h260v88H40Z" fill="none" stroke="#3f4c66" stroke-opacity=".55" stroke-width="3"/>'
        '<path d="M56 86' + "".join("l11 -12 11 12" for _ in range(11)) + 'M56 120' + "".join("l11 12 11 -12" for _ in range(11)) + '" fill="none" stroke="#3f4c66" stroke-opacity=".6" stroke-width="4" stroke-linejoin="round"/><circle cx="170" cy="102" r="14" fill="none" stroke="#3f4c66" stroke-opacity=".6" stroke-width="4"/>'
        '<path d="M14 22h312" stroke="#fff" stroke-opacity=".7" stroke-width="3"/>'
        '<rect x="148" y="182" width="44" height="26" rx="4" fill="#6f7f9d"/>'
        '<rect x="152" y="206" width="36" height="200" rx="10" fill="url(#grip)"/>'
        + "".join(f'<path d="M152 {222 + i * 22}l36 12" stroke="#2a1a10" stroke-width="5"/>' for i in range(8))
        + '<circle cx="170" cy="416" r="18" fill="#c9a24a"/><path d="M170 432c-26 40-6 80 18 64" fill="none" stroke="#5a3b26" stroke-width="7" stroke-linecap="round"/>'
        "</g></g>"
    )
    still = ".flash{opacity:.85}"
    return svg("A storm over golden spires, a war hammer floating in lightning", style, defs, "".join(body), still)


# ─────────────── LOKI: the Sacred Timeline ───────────────
def loki():
    r = random.Random(11)
    style = """
.br{fill:none;stroke-linecap:round;stroke-dasharray:1000;stroke-dashoffset:1000;animation:grow 2.6s cubic-bezier(.3,.6,.3,1) forwards}
.node{opacity:0;animation:pop .6s forwards, pulse 3s 3s ease-in-out infinite}
.s1{animation:tw 3s infinite}.s2{animation:tw 4.5s 1s infinite}.s3{animation:tw 6s 2s infinite}
.mote{animation:float 14s linear infinite}
.door{animation:spin 24s linear infinite;transform-origin:1290px 250px}.door2{animation:spin 16s linear infinite reverse;transform-origin:1290px 250px}
.helm{animation:glitch 6s steps(1) infinite}
.trunkglow{animation:pulse 4s ease-in-out infinite}
@keyframes grow{to{stroke-dashoffset:0}}
@keyframes pop{to{opacity:1}}
@keyframes pulse{50%{opacity:.45}}
@keyframes tw{50%{opacity:.15}}
@keyframes float{to{transform:translateY(-300px)}}
@keyframes spin{to{transform:rotate(360deg)}}
@keyframes glitch{0%,100%{transform:none;opacity:1}91%{transform:translateX(-10px);opacity:.55}93%{transform:translateX(8px) skewX(-8deg)}95%{transform:none;opacity:.8}}"""
    defs = """
<radialGradient id="void" cx="50%" cy="70%" r="75%"><stop offset="0" stop-color="#103322"/><stop offset=".55" stop-color="#071710"/><stop offset="1" stop-color="#020604"/></radialGradient>
<linearGradient id="tl" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#2fd08a"/><stop offset=".7" stop-color="#9be8c0"/><stop offset="1" stop-color="#e9c46a"/></linearGradient>
<radialGradient id="bloom"><stop offset="0" stop-color="#2fd08a" stop-opacity=".5"/><stop offset="1" stop-color="#2fd08a" stop-opacity="0"/></radialGradient>
<radialGradient id="tva"><stop offset=".6" stop-color="#ff8a3d" stop-opacity="0"/><stop offset=".8" stop-color="#ff8a3d" stop-opacity=".35"/><stop offset="1" stop-color="#ff8a3d" stop-opacity="0"/></radialGradient>
<filter id="gl" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="5" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>"""
    body = ['<rect width="1600" height="900" fill="url(#void)"/>']
    stars = "".join(
        f'<circle class="s{r.randint(1, 3)}" cx="{f(r.uniform(0, W))}" cy="{f(r.uniform(0, H))}" r="{r.uniform(0.6, 2.2):.1f}" fill="{r.choice(["#9be8c0", "#e9c46a", "#ecf5ee"])}" opacity="{r.uniform(.3, .9):.2f}"/>'
        for _ in range(140)
    )
    body.append(stars)
    # TVA time door, upper right.
    body.append(
        '<circle cx="1290" cy="250" r="150" fill="url(#tva)"/>'
        '<g fill="none" stroke="#ff8a3d"><circle class="door" cx="1290" cy="250" r="110" stroke-width="3" stroke-dasharray="60 14 6 14" stroke-opacity=".75"/>'
        '<circle class="door2" cx="1290" cy="250" r="88" stroke-width="1.5" stroke-dasharray="3 9" stroke-opacity=".6"/></g>'
    )
    body.append('<ellipse class="trunkglow" cx="800" cy="760" rx="520" ry="260" fill="url(#bloom)"/>')
    # The timeline: one trunk that keeps forking, drawn in from the root.
    branches, nodes = [], []

    def grow(x, y, ang, ln, wdt, depth, delay):
        if depth == 0 or ln < 30:
            return
        x2, y2 = x + ln * math.cos(ang), y + ln * math.sin(ang)
        c1 = (x + ln * 0.5 * math.cos(ang + r.uniform(-.4, .4)), y + ln * 0.5 * math.sin(ang + r.uniform(-.4, .4)))
        branches.append((f"M{f(x)} {f(y)}Q{f(c1[0])} {f(c1[1])} {f(x2)} {f(y2)}", wdt, delay))
        nodes.append((x2, y2, delay + 0.9, max(2, wdt * 0.9)))
        n = 2 if depth > 1 else r.choice([1, 2])
        for k in range(n):
            spread = r.uniform(0.35, 0.75) * (1 if k else -1)
            grow(x2, y2, ang + spread + r.uniform(-.15, .15), ln * r.uniform(.68, .82), wdt * 0.72, depth - 1, delay + 0.45)

    body_tl = []
    grow(800, 920, -math.pi / 2, 200, 7, 1, 0)
    grow(800, 720, -math.pi / 2 - 0.55, 190, 5.5, 6, 0.4)
    grow(800, 720, -math.pi / 2 + 0.55, 190, 5.5, 6, 0.4)
    grow(800, 720, -math.pi / 2 + r.uniform(-.1, .1), 170, 5, 5, 0.5)
    for d, wdt, delay in branches:
        body_tl.append(f'<path class="br" d="{d}" stroke-width="{wdt:.1f}" style="animation-delay:{delay:.2f}s"/>')
    for x, y, delay, rad in nodes[::2]:
        body_tl.append(f'<circle class="node" cx="{f(x)}" cy="{f(y)}" r="{rad:.1f}" fill="#e9c46a" style="animation-delay:{delay:.2f}s,{delay + 2:.2f}s"/>')
    body.append(f'<g stroke="url(#tl)" filter="url(#gl)">{"".join(body_tl)}</g>')
    motes = "".join(
        f'<circle class="mote" cx="{f(r.uniform(200, 1400))}" cy="{f(r.uniform(500, 1000))}" r="{r.uniform(1, 2.6):.1f}" fill="#9be8c0" opacity=".6" style="animation-delay:-{r.uniform(0, 14):.1f}s"/>'
        for _ in range(40)
    )
    body.append(motes)
    # Horned helmet, gold, hovering above the branches.
    body.append(
        '<g class="helm" filter="url(#gl)"><g transform="translate(680 70) scale(.47)" fill="#e9c46a">'
        '<path d="M196 196C134 150 112 84 146 18c6 76 44 124 92 150Z"/><path d="M316 196c62-46 84-112 50-178-6 76-44 124-92 150Z"/>'
        '<path fill-rule="evenodd" d="M256 160c76 0 116 44 116 104v86c0 70-48 132-116 132s-116-62-116-132v-86c0-60 40-104 116-104Zm-58 160h116v40l-22 70h-72l-22-70Z"/></g></g>'
    )
    still = ".br{stroke-dashoffset:0}.node{opacity:1}"
    return svg("A glowing timeline branching endlessly through a green void, a horned helmet above it", style, defs, "".join(body), still)


# ─────────────── IRON MAN: armour HUD powering up ───────────────
REACTOR_DEFS = """
<linearGradient id="casing" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#d9dee6"/><stop offset=".45" stop-color="#7d8794"/><stop offset="1" stop-color="#2c3139"/></linearGradient>
<linearGradient id="copper" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#5a3414"/><stop offset=".5" stop-color="#d08a45"/><stop offset="1" stop-color="#5a3414"/></linearGradient>
<radialGradient id="gapglow"><stop offset=".55" stop-color="#67e0ff" stop-opacity="0"/><stop offset=".8" stop-color="#9eeeff" stop-opacity=".9"/><stop offset="1" stop-color="#67e0ff" stop-opacity="0"/></radialGradient>
<radialGradient id="coreG"><stop offset="0" stop-color="#ffffff"/><stop offset=".35" stop-color="#dffaff"/><stop offset=".7" stop-color="#7fe6ff"/><stop offset="1" stop-color="#2bb8e6"/></radialGradient>
<radialGradient id="bloom"><stop offset="0" stop-color="#e9fbff" stop-opacity=".9"/><stop offset=".4" stop-color="#67e0ff" stop-opacity=".35"/><stop offset="1" stop-color="#67e0ff" stop-opacity="0"/></radialGradient>
<linearGradient id="collar" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffe3a3"/><stop offset=".5" stop-color="#c88f2a"/><stop offset="1" stop-color="#5a3a0c"/></linearGradient>
<linearGradient id="glare" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".35"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>"""


def reactor_css(cx, cy):
    return f"""
.rx{{transform-origin:{cx}px {cy}px}}
.rspin{{animation:rspin 24s linear infinite}}.rspin2{{animation:rspin 10s linear infinite reverse}}
.gap{{transform-origin:{cx}px {cy}px;animation:gap 2.6s ease-in-out infinite}}
.cg{{opacity:0;animation:cg 1.8s ease-in-out infinite}}
.glare{{animation:glare 5s 1.5s ease-in-out infinite}}
.flick{{animation:flick 3.7s steps(1) infinite}}
@keyframes rspin{{to{{transform:rotate(360deg)}}}}
@keyframes gap{{50%{{opacity:.6;transform:scale(1.03)}}}}
@keyframes cg{{0%,100%{{opacity:0}}15%{{opacity:.85}}}}
@keyframes glare{{0%{{transform:translateX(-260px) skewX(-25deg)}}45%,100%{{transform:translateX(260px) skewX(-25deg)}}}}
@keyframes flick{{0%,100%{{opacity:1}}62%{{opacity:.82}}64%{{opacity:1}}}}"""


def reactor(cx, cy, s=1.0, uid="r"):
    """Original chest reactor, radius about 212*s: screwed casing, notched bezel, wound copper coils,
    gold collar, layered core under a glass lens."""
    R = lambda v: f(v * s)
    screws = "".join(
        f'<g transform="rotate({i * 45 + 22.5} {cx} {cy})"><circle cx="{cx}" cy="{f(cy - 194 * s)}" r="{R(9)}" fill="#59616c" stroke="#1b1f25" stroke-width="{R(2)}"/>'
        f'<path d="M{f(cx - 6 * s)} {f(cy - 194 * s)}h{R(12)}" stroke="#1b1f25" stroke-width="{R(2.5)}"/></g>'
        for i in range(8)
    )
    notches = "".join(f'<rect x="{f(cx - 3 * s)}" y="{f(cy - 178 * s)}" width="{R(6)}" height="{R(12)}" fill="#0b0e12" transform="rotate({i * 15} {cx} {cy})"/>' for i in range(24))
    wire = "".join(f'<path d="M{f(cx - 15 * s)} {f(cy - (146 - k * 7) * s)}h{R(30)}" stroke="#3a210c" stroke-width="{R(2)}"/>' for k in range(6))
    coils = "".join(
        f'<g transform="rotate({i * 30} {cx} {cy})"><rect x="{f(cx - 15 * s)}" y="{f(cy - 150 * s)}" width="{R(30)}" height="{R(44)}" rx="{R(4)}" fill="url(#copper)"/>{wire}'
        f'<rect class="cg" x="{f(cx - 15 * s)}" y="{f(cy - 150 * s)}" width="{R(30)}" height="{R(44)}" rx="{R(4)}" fill="#bff4ff" style="animation-delay:{i * .15:.2f}s"/></g>'
        for i in range(12)
    )
    spokes = "".join(f'<path d="M{cx} {f(cy - 58 * s)}V{f(cy - 90 * s)}" transform="rotate({i * 60} {cx} {cy})"/>' for i in range(6))
    return (
        f'<clipPath id="lens{uid}"><circle cx="{cx}" cy="{cy}" r="{R(100)}"/></clipPath>'
        f'<circle class="gap" cx="{cx}" cy="{cy}" r="{R(300)}" fill="url(#bloom)" opacity=".7"/>'
        f'<circle cx="{cx}" cy="{cy}" r="{R(212)}" fill="url(#casing)" stroke="#15181d" stroke-width="{R(4)}"/>'
        f'<circle cx="{cx}" cy="{cy}" r="{R(204)}" fill="none" stroke="#fff" stroke-opacity=".35" stroke-width="{R(2)}"/>'
        f"{screws}"
        f'<circle cx="{cx}" cy="{cy}" r="{R(182)}" fill="#1a1f26" stroke="#0b0e12" stroke-width="{R(3)}"/>{notches}'
        f'<circle class="gap" cx="{cx}" cy="{cy}" r="{R(160)}" fill="url(#gapglow)"/>'
        f'<g class="rx rspin">{coils}</g>'
        f'<circle cx="{cx}" cy="{cy}" r="{R(104)}" fill="#0a141a" stroke="url(#collar)" stroke-width="{R(12)}"/>'
        f'<g fill="none" stroke="#67e0ff"><circle cx="{cx}" cy="{cy}" r="{R(88)}" stroke-opacity=".7" stroke-width="{R(2)}"/>'
        f'<circle class="rx rspin2" cx="{cx}" cy="{cy}" r="{R(76)}" stroke-width="{R(5)}" stroke-dasharray="{R(18)} {R(8)}" stroke-opacity=".8"/>'
        f'<g stroke="#9eeeff" stroke-opacity=".6" stroke-width="{R(3)}">{spokes}</g></g>'
        f'<g class="flick"><circle cx="{cx}" cy="{cy}" r="{R(80)}" fill="url(#bloom)"/>'
        f'<circle class="core" cx="{cx}" cy="{cy}" r="{R(56)}" fill="url(#coreG)"/>'
        f'<circle cx="{cx}" cy="{cy}" r="{R(30)}" fill="#fff"/></g>'
        # glass lens: tint, curved highlight, moving glare
        f'<circle cx="{cx}" cy="{cy}" r="{R(100)}" fill="#cfefff" fill-opacity=".06"/>'
        f'<path d="M{f(cx - 70 * s)} {f(cy - 50 * s)}A{R(86)} {R(86)} 0 0 1 {f(cx + 20 * s)} {f(cy - 84 * s)}" fill="none" stroke="#fff" stroke-opacity=".55" stroke-width="{R(6)}" stroke-linecap="round"/>'
        f'<g clip-path="url(#lens{uid})"><rect class="glare" x="{f(cx - 40 * s)}" y="{f(cy - 110 * s)}" width="{R(50)}" height="{R(220)}" fill="url(#glare)"/></g>'
    )



def ironman():
    r = random.Random(3)
    cx, cy = 1000, 430
    style = f"""
.rot{{transform-origin:{cx}px {cy}px}}
.boot{{opacity:0;animation:boot .9s steps(6) forwards}}
.power{{transform-origin:{cx}px {cy}px;opacity:0;animation:power 1.2s cubic-bezier(.2,.8,.2,1) forwards}}
.a1{{animation:spin 40s linear infinite}}.a2{{animation:spin 14s linear infinite reverse}}.a3{{animation:spin 22s linear infinite}}.scan{{animation:spin 5s linear infinite}}
.core{{transform-origin:{cx}px {cy}px;animation:charge 1.4s .8s both,core 2.6s 2.2s ease-in-out infinite}}
.coil{{animation:coil 1.2s ease-in-out infinite}}
.wave1,.wave2{{transform-origin:{cx}px {cy}px;opacity:0;animation:shock 3s 2.2s ease-out infinite}}.wave2{{animation-delay:3.7s}}
.blink{{animation:blink 1.4s steps(2) infinite}}.b2{{animation-delay:.5s}}.b3{{animation-delay:.9s}}
.wave{{stroke-dasharray:14 6;animation:wavey 1.2s linear infinite}}
.bar{{transform-box:fill-box;transform-origin:bottom;animation:bar 1.8s ease-in-out infinite}}
.sweep{{animation:sweep 6s 2s ease-in-out infinite;opacity:0}}
.sheen{{animation:sheen 7s 1s ease-in-out infinite}}
.stream{{animation:stream 6s linear infinite}}
.ret{{animation:hunt 9s 2.4s ease-in-out infinite;opacity:0}}
.lock{{transform-box:fill-box;transform-origin:center;animation:lock 3s 2.4s ease-in-out infinite}}
@keyframes boot{{0%{{opacity:0}}30%{{opacity:.9}}45%{{opacity:.1}}60%{{opacity:1}}75%{{opacity:.4}}100%{{opacity:1}}}}
@keyframes power{{from{{opacity:0;transform:scale(.6) rotate(-40deg)}}to{{opacity:1;transform:none}}}}
@keyframes spin{{to{{transform:rotate(360deg)}}}}
@keyframes charge{{0%{{transform:scale(0);opacity:0}}70%{{transform:scale(1.5);opacity:1}}100%{{transform:scale(1)}}}}
@keyframes core{{50%{{opacity:.75;transform:scale(1.12)}}}}
@keyframes coil{{0%,100%{{fill:#7a4f25}}20%{{fill:#ffcf7a}}}}
@keyframes shock{{0%{{transform:scale(.4);opacity:.9}}100%{{transform:scale(5.5);opacity:0}}}}
@keyframes blink{{50%{{opacity:.2}}}}
@keyframes wavey{{to{{stroke-dashoffset:-40}}}}
@keyframes bar{{50%{{transform:scaleY(.35)}}}}
@keyframes sweep{{0%,100%{{transform:translateY(-120px);opacity:0}}20%,80%{{opacity:.5}}50%{{transform:translateY(900px)}}}}
@keyframes sheen{{0%{{transform:translateX(-700px)}}40%,100%{{transform:translateX(2300px)}}}}
@keyframes stream{{to{{transform:translateY(-300px)}}}}
@keyframes hunt{{0%{{opacity:0;transform:translate(1330px,260px)}}6%{{opacity:1}}30%{{transform:translate(1330px,260px)}}40%{{transform:translate(1250px,600px)}}63%{{transform:translate(1250px,600px)}}73%{{transform:translate(1420px,470px)}}94%{{opacity:1;transform:translate(1420px,470px)}}100%{{opacity:0;transform:translate(1420px,470px)}}}}
@keyframes lock{{0%,100%{{transform:scale(1.6) rotate(45deg);opacity:.4}}25%,80%{{transform:none;opacity:1}}}}"""
    style += reactor_css(cx, cy)
    defs = f"""
<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0b0c10"/><stop offset="1" stop-color="#16161c"/></linearGradient>
<linearGradient id="red" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#d23a32"/><stop offset=".5" stop-color="#8e1a17"/><stop offset="1" stop-color="#3a0907"/></linearGradient>
<linearGradient id="gold" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffd98a"/><stop offset=".5" stop-color="#c88f2a"/><stop offset="1" stop-color="#5a3a0c"/></linearGradient>
<radialGradient id="arc"><stop offset="0" stop-color="#f2fdff"/><stop offset=".2" stop-color="#b8f2ff" stop-opacity=".9"/><stop offset=".5" stop-color="#67e0ff" stop-opacity=".3"/><stop offset="1" stop-color="#67e0ff" stop-opacity="0"/></radialGradient>
<linearGradient id="wedge" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#67e0ff" stop-opacity="0"/><stop offset="1" stop-color="#67e0ff" stop-opacity=".45"/></linearGradient>
<linearGradient id="shine" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".22"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
<pattern id="hex" width="56" height="100" patternUnits="userSpaceOnUse"><path d="M28 66 0 50V16L28 0l28 16v34L28 66v34" fill="none" stroke="#67e0ff" stroke-opacity=".09"/></pattern>
<filter id="gl" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="8" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<linearGradient id="scanl" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#67e0ff" stop-opacity="0"/><stop offset="1" stop-color="#67e0ff" stop-opacity=".35"/></linearGradient>
""" + REACTOR_DEFS + f"""<clipPath id="left"><rect x="{cx - 470}" y="{cy - 190}" width="150" height="380"/></clipPath>"""
    plates = [
        ("red", "M0 0H330L250 220 0 260Z"), ("gold", "M0 280 240 240 300 470 0 520Z"), ("red", "M0 540 300 490 360 760 0 900Z"),
        ("red", "M1600 0H1360L1420 180 1600 220Z"), ("gold", "M1600 240 1430 200 1390 420 1600 470Z"), ("red", "M1600 490 1380 440 1330 720 1600 900Z"),
        ("red", "M380 900 420 800H620L660 900Z"),
    ]
    defs += '<clipPath id="plates">' + "".join(f'<path d="{d}"/>' for _, d in plates) + "</clipPath>"
    body = ['<rect width="1600" height="900" fill="url(#bg)"/>']
    for g, d in plates:
        body.append(f'<path d="{d}" fill="url(#{g})" opacity=".6" stroke="#000" stroke-opacity=".6" stroke-width="4"/>')
    # Light glinting across the armour plates.
    body.append('<g clip-path="url(#plates)"><rect class="sheen" x="0" y="0" width="500" height="900" fill="url(#shine)" transform="skewX(-20)"/></g>')
    for _ in range(26):
        x = r.choice([r.uniform(20, 280), r.uniform(1360, 1580)])
        body.append(f'<circle cx="{f(x)}" cy="{f(r.uniform(30, 870))}" r="3.5" fill="#2a2a30" stroke="#888" stroke-opacity=".4"/>')
    body.append('<rect width="1600" height="900" fill="url(#hex)"/>')
    body.append(f'<circle cx="{cx}" cy="{cy}" r="420" fill="url(#arc)" opacity=".5"/>')
    # Shockwaves from the core, once it is charged.
    body.append(f'<g fill="none" stroke="#9eeeff" stroke-width="3"><circle class="wave1" cx="{cx}" cy="{cy}" r="60"/><circle class="wave2" cx="{cx}" cy="{cy}" r="60"/></g>')
    # HUD rings power on one after another.
    ticks = "".join(f'<line x1="{cx}" y1="{cy - 330}" x2="{cx}" y2="{cy - (306 if i % 5 == 0 else 318)}" transform="rotate({i * 5} {cx} {cy})"/>' for i in range(72))
    body.append(f'<g class="power" style="animation-delay:.9s"><g class="rot a1" stroke="#67e0ff" stroke-opacity=".55" stroke-width="2">{ticks}</g></g>')
    body.append(f'<g fill="none" stroke="#67e0ff">'
                f'<g class="power" style="animation-delay:.6s"><circle class="rot a1" cx="{cx}" cy="{cy}" r="290" stroke-opacity=".3" stroke-dasharray="2 8"/></g>'
                f'<g class="power" style="animation-delay:.4s"><circle class="rot a2" cx="{cx}" cy="{cy}" r="262" stroke-width="6" stroke-opacity=".6" stroke-dasharray="180 30 40 30 90 60"/></g>'
                f'<g class="power" style="animation-delay:.2s"><circle class="rot a3" cx="{cx}" cy="{cy}" r="236" stroke-width="2" stroke-opacity=".5" stroke-dasharray="1 5"/></g></g>')
    body.append(f'<g class="boot" style="animation-delay:1.6s"><path class="rot scan" d="M{cx} {cy}L{cx + 300} {cy}A300 300 0 0 0 {f(cx + 300 * math.cos(-0.6))} {f(cy + 300 * math.sin(-0.6))}Z" fill="url(#wedge)" opacity=".5"/></g>')
    body.append(f'<g filter="url(#gl)">{reactor(cx, cy)}</g>')
    # HUD side readouts boot in.
    hud = [f'<path class="boot" style="animation-delay:1s" d="M{cx - 420} {cy - 200}h-60v400h60M{cx + 420} {cy - 200}h60v400h-60" fill="none" stroke="#67e0ff" stroke-opacity=".45" stroke-width="2"/>']
    stream = []
    for i in range(18):
        y = cy - 180 + i * 34
        stream.append(f'<rect class="blink b{i % 3 + 1}" x="{cx - 465}" y="{y}" width="{f(r.uniform(18, 40))}" height="6" fill="#67e0ff" opacity=".7"/>')
        stream.append(f'<rect x="{cx - 465 + 46}" y="{y}" width="{f(r.uniform(40, 100))}" height="6" fill="#67e0ff" opacity=".3"/>')
    hud.append(f'<g class="boot" style="animation-delay:1.2s" clip-path="url(#left)"><g class="stream">{"".join(stream)}</g></g>')
    bars = "".join(
        f'<rect class="bar" x="{cx + 440 + i * 12}" y="{f(cy + 190 - h)}" width="7" height="{f(h)}" fill="#f2b233" opacity=".75" style="animation-delay:-{i * .2:.1f}s"/>'
        for i, h in enumerate(r.uniform(30, 110) for _ in range(9))
    )
    hud.append(f'<g class="boot" style="animation-delay:1.4s">{bars}</g>')
    wave = " ".join(f"{f(cx + 430 + i * 6)},{f(cy - 120 + 26 * math.sin(i * 0.7) * math.sin(i * 0.13))}" for i in range(22))
    hud.append(f'<polyline class="wave boot" style="animation-delay:1.5s" points="{wave}" fill="none" stroke="#67e0ff" stroke-width="2"/>')
    hud.append(f'<path class="boot" style="animation-delay:1.1s" d="M{cx - 40} {cy - 360}h80M{cx} {cy - 372}v24M{cx - 40} {cy + 360}h80" stroke="#f2b233" stroke-opacity=".6" stroke-width="2"/>')
    body.append("".join(hud))
    # Targeting reticle hunts across the plates and locks on.
    body.append(
        '<g class="ret"><g class="lock" fill="none" stroke="#ff4a4a" stroke-width="3">'
        '<path d="M-40 -20v-20h20M40 -20v-20h-20M-40 20v20h20M40 20v20h-20"/><circle r="10" stroke-width="2"/><path d="M0 -56v14M0 42v14M-56 0h14M42 0h14" stroke-width="2"/></g>'
        '<rect x="52" y="-30" width="54" height="5" fill="#ff4a4a" opacity=".8"/><rect x="52" y="-18" width="34" height="5" fill="#ff4a4a" opacity=".5"/></g>'
    )
    body.append('<rect class="sweep" width="1600" height="120" fill="url(#scanl)"/>')
    still = ".boot,.power,.core{opacity:1}.sweep,.ret,.wave1,.wave2{opacity:0}"
    return svg("Inside a red and gold armoured suit: a reactor charges up as heads-up displays power on", style, defs, "".join(body), still)


# ─────────────── DOCTOR DOOM: Latveria by night ───────────────
# Sorcerer brief (docs/themes.md): an original cloaked sorcerer, centred and facing the viewer, rendered realistically:
# a cowl draped over the head (rounded crown, soft off-centre peak, wide at the temples) in dark woven olive cloth,
# a deep brow shadow over the face with two narrow glowing eyes. One armoured hand is raised, palm out, releasing a burst of green
# power with lightning. Original shapes throughout: no faceplate, no chest clasp.
HOOD = "M264 40C250 44 236 46 222 50C170 64 140 108 134 162C128 212 136 246 124 292C114 330 98 362 82 394C150 412 362 412 430 394C414 362 398 330 388 292C376 246 384 212 378 162C372 104 334 56 264 40Z"
OPENING = "M256 120C214 122 188 152 184 200C180 250 192 300 214 336C228 358 284 358 298 336C320 300 332 250 328 200C324 152 298 122 256 120Z"
CLOAK = "M0 512C20 450 70 410 130 392C180 380 332 380 382 392C442 410 492 450 512 512Z"
FIGURE_CSS = """<style>.orb{transform-box:fill-box;transform-origin:center;animation:orbp 1.8s ease-in-out infinite}
.orbglow{transform-box:fill-box;transform-origin:center;animation:orbp 1.8s ease-in-out infinite}
.crack{opacity:0;animation:crack 2.4s steps(1) infinite}
@keyframes orbp{50%{transform:scale(1.18);opacity:.8}}
@keyframes crack{0%{opacity:1}8%{opacity:.2}14%{opacity:1}26%{opacity:0}}
@media (prefers-reduced-motion:reduce){.orb,.orbglow,.crack{animation:none}.crack{opacity:.9}}</style>"""

# Cel palette
OL1, OL2, OL3, OL4 = "#6f7a4c", "#45512f", "#252e1b", "#0b0f08"
ST1, ST2, ST3 = "#f4f7f5", "url(#gSteel)", "url(#gSteelD)"


def gauntlet():
    """Original armoured hand, palm out, origin at the palm centre. Fingers are segmented steel plates."""
    out = [
        # cuff: flared plate split into lit and shadow halves
        f'<path d="M-50 44 50 44 62 120-62 120Z" fill="{ST2}"/><path d="M0 44 50 44 62 120 0 120Z" fill="{ST3}"/>',
        f'<path d="M-50 44 50 44 52 58-52 58Z" fill="{ST1}"/><path d="M-58 96H58" stroke="{OL4}" stroke-width="3"/>',
        # palm plate
        f'<path d="M-44 -30Q-50 30-30 48H30Q50 30 44-30Z" fill="{ST2}"/><path d="M0 -30H44Q50 30 30 48H0Z" fill="{ST3}"/>',
        f'<path d="M-44 -30Q-50 30-30 48" fill="none" stroke="{ST1}" stroke-width="4"/>',
    ]
    fingers = [(-33, -30, -20, (32, 26, 20)), (-11, -36, -6, (36, 29, 22)), (11, -36, 6, (34, 27, 21)), (33, -30, 18, (28, 23, 18))]
    for bx, by, ang, segs in fingers:
        g, y = [], 0
        for k, ln in enumerate(segs):
            w = 24 - k * 3
            g.append(f'<rect x="{-w / 2:.1f}" y="{y - ln}" width="{w}" height="{ln}" rx="{w / 2 - 1:.1f}" fill="{ST2}"/>'
                     f'<rect x="{-w / 2:.1f}" y="{y - ln}" width="{w / 2:.1f}" height="{ln}" rx="2" fill="{ST1}" opacity=".85"/>'
                     f'<path d="M{-w / 2:.1f} {y - 2}h{w}" stroke="{OL4}" stroke-width="2.5"/>')
            y -= ln + 3
        out.append(f'<g transform="translate({bx} {by}) rotate({ang})">{"".join(g)}</g>')
    out.append(f'<g transform="translate(-42 6) rotate(-62)"><rect x="-9" y="-30" width="18" height="30" rx="8" fill="{ST2}"/><rect x="-8" y="-56" width="16" height="24" rx="7" fill="{ST2}"/>'
               f'<rect x="-9" y="-30" width="9" height="30" rx="2" fill="{ST1}" opacity=".85"/><path d="M-8 -31h16" stroke="{OL4}" stroke-width="2.5"/></g>')
    return "".join(out)


def masked_figure(eyes_cls="eye"):
    """Realistic hooded sorcerer in a 512 box with a raised gauntlet releasing power (name kept for call sites).
    Woven cloth with soft folds, a cowl draped over the head, a deep brow shadow, metal with real highlights."""
    r = random.Random(23)
    bolts = []
    for i, ang in enumerate([-160, -120, -60, -20, 20, 150]):
        ln = r.uniform(110, 190)
        br = []
        p = bolt(r, 0, 0, ln * math.cos(math.radians(ang)), ln * math.sin(math.radians(ang)), 30, 4, br)
        g = "".join(f'<polyline points="{pts(q)}"/>' for q in [p] + br)
        bolts.append(f'<g class="crack" style="animation-delay:{i * .37:.2f}s"><g stroke="#3ddc84" stroke-width="7" filter="url(#gl)">{g}</g><g stroke="#f2fff7" stroke-width="2">{g}</g></g>')
    sparks = "".join(f'<path d="M{f(x)} {f(y)}l3-9 3 9-3 3Z" fill="#c9ffdf"/>' for x, y in [(-70, -90), (80, -60), (-96, 20), (60, 70), (110, -10), (-20, -120)])
    defs = (
        "<defs>"
        '<pattern id="fWeave" width="5" height="5" patternUnits="userSpaceOnUse"><path d="M0 5 5 0M-1 1 1-1M4 6 6 4" stroke="#000" stroke-opacity=".3"/></pattern>'
        '<linearGradient id="fHood" x1=".2" y1="0" x2=".8" y2="1"><stop offset="0" stop-color="#4a5a3e"/><stop offset=".4" stop-color="#26341f"/><stop offset="1" stop-color="#080c06"/></linearGradient>'
        '<linearGradient id="fCloak" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#202c19"/><stop offset="1" stop-color="#040603"/></linearGradient>'
        '<linearGradient id="fBrow" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#000"/><stop offset=".55" stop-color="#000" stop-opacity=".85"/><stop offset="1" stop-color="#000" stop-opacity="0"/></linearGradient>'
        '<radialGradient id="fHole" cx="50%" cy="55%" r="60%"><stop offset="0" stop-color="#121a12"/><stop offset=".7" stop-color="#050805"/><stop offset="1" stop-color="#000"/></radialGradient>'
        '<radialGradient id="fSpill"><stop offset="0" stop-color="#3ddc84" stop-opacity=".5"/><stop offset="1" stop-color="#3ddc84" stop-opacity="0"/></radialGradient>'
        '<linearGradient id="gSteel" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#eef2f0"/><stop offset=".35" stop-color="#a7b1ac"/><stop offset=".7" stop-color="#59625d"/><stop offset="1" stop-color="#8fe8b4"/></linearGradient>'
        '<linearGradient id="gSteelD" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#7c8681"/><stop offset=".6" stop-color="#2f3633"/><stop offset="1" stop-color="#4fb07c"/></linearGradient>'
        '<linearGradient id="fFadeG" x1="0" y1="0" x2="0" y2="1"><stop offset=".72" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>'
        '<mask id="fFade"><rect width="512" height="512" fill="url(#fFadeG)"/></mask>'
        '<filter id="fSoft" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="6"/></filter>'
        '<filter id="fSoft2" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="2.5"/></filter>'
        f'<clipPath id="fHoodC"><path d="{HOOD}"/></clipPath><clipPath id="fCloakC"><path d="{CLOAK}"/></clipPath><clipPath id="fHoleC"><path d="{OPENING}"/></clipPath>'
        "</defs>"
    )
    return (
        FIGURE_CSS + defs + '<g mask="url(#fFade)">'
        # cloak: base, weave, soft folds
        + f'<path fill="url(#fCloak)" d="{CLOAK}"/>'
        '<g clip-path="url(#fCloakC)"><rect width="512" height="512" fill="url(#fWeave)"/>'
        '<g filter="url(#fSoft)" fill="none" stroke-linecap="round">'
        '<path d="M120 404C104 444 92 484 84 524M196 392C186 440 180 486 178 524M330 394C340 440 348 486 352 524M398 408C414 446 428 486 436 524" stroke="#000" stroke-opacity=".75" stroke-width="18"/>'
        '<path d="M150 398C138 440 128 484 122 524M372 400C384 442 394 484 400 524" stroke="#5d7050" stroke-opacity=".35" stroke-width="12"/>'
        '<path d="M40 470C74 430 116 404 160 392" stroke="#7d9070" stroke-opacity=".45" stroke-width="10"/></g></g>'
        # hood: base, weave, folds that follow the skull, rim light on the left
        f'<path fill="url(#fHood)" d="{HOOD}"/>'
        '<g clip-path="url(#fHoodC)"><rect width="512" height="512" fill="url(#fWeave)"/>'
        '<g filter="url(#fSoft)" fill="none" stroke-linecap="round">'
        '<path d="M262 44C238 70 222 100 214 128M262 44C290 70 306 98 312 126M150 200C144 250 146 300 128 360M366 200C372 250 372 300 388 360" stroke="#000" stroke-opacity=".6" stroke-width="14"/>'
        '<path d="M230 52C190 70 162 104 150 150M160 230C156 270 150 310 138 350" stroke="#a3b493" stroke-opacity=".3" stroke-width="12"/></g>'
        '<path d="M384 180C392 240 388 300 404 360" stroke="#000" stroke-opacity=".5" stroke-width="44" fill="none" filter="url(#fSoft)"/></g>'
        '<path d="M262 41C220 46 176 68 152 112C140 134 134 156 134 176" fill="none" stroke="#c7d6b8" stroke-opacity=".55" stroke-width="3" filter="url(#fSoft2)"/>'
        # the opening: deep shadow, thick lip, brow overhang
        f'<path fill="url(#fHole)" d="{OPENING}"/>'
        f'<path d="{OPENING}" fill="none" stroke="#0e140c" stroke-width="16"/>'
        '<path d="M214 336C192 300 180 250 184 200 188 152 214 122 256 120" fill="none" stroke="#6b7d5c" stroke-opacity=".55" stroke-width="4" filter="url(#fSoft2)"/>'
        '<g clip-path="url(#fHoleC)"><rect x="170" y="110" width="172" height="120" fill="url(#fBrow)"/>'
        # a face just visible, lit from below by the green power
        '<g filter="url(#fSoft2)"><path d="M256 236C254 262 250 282 244 298C252 304 260 304 268 298C262 282 258 262 256 236Z" fill="#2c3a2c" opacity=".7"/>'
        '<ellipse cx="226" cy="300" rx="16" ry="8" fill="#2f6e48" opacity=".16"/><ellipse cx="286" cy="300" rx="16" ry="8" fill="#2f6e48" opacity=".16"/>'
        '<path d="M240 328Q256 332 272 328" stroke="#2f6e48" stroke-opacity=".25" stroke-width="3" fill="none"/></g></g>'
        # narrow eyes in the brow shadow
        f'<g class="{eyes_cls}"><g filter="url(#gl)"><path d="M210 236 248 248 245 255 213 246Z" fill="#3ddc84" opacity=".55"/><path d="M302 236 264 248 267 255 299 246Z" fill="#3ddc84" opacity=".55"/></g>'
        '<path d="M214 239 246 250 244 254 216 245Z" fill="#f4fff8"/><path d="M298 239 266 250 268 254 296 245Z" fill="#f4fff8"/></g>'
        # light from the power spilling onto the cloak
        '<ellipse cx="372" cy="420" rx="170" ry="120" fill="url(#fSpill)"/>'
        # the raised hand releasing power
        '<g transform="translate(366 384) rotate(-8) scale(1.2)">'
        '<circle class="orbglow" r="120" fill="url(#halo)"/>'
        f'<g fill="none" stroke-linejoin="round" stroke-linecap="round">{"".join(bolts)}</g>'
        f"{gauntlet()}"
        '<circle class="orbglow" r="58" fill="#3ddc84" opacity=".55" filter="url(#gl)"/>'
        '<circle class="orb" r="30" fill="#f4fff8" filter="url(#gl)"/>'
        f'<g class="crack" style="animation-delay:.9s">{sparks}</g>'
        "</g></g>"
    )


def doom():
    r = random.Random(5)
    mx, my = 1060, 430
    ccy = my + 30
    style = f"""
.fog1{{animation:drift 60s linear infinite alternate}}.fog2{{animation:drift 45s linear infinite alternate-reverse}}
.lit1{{animation:flick 3s infinite}}.lit2{{animation:flick 4.7s 1s infinite}}.lit3{{opacity:.9}}
.rise{{transform-origin:{mx}px {my + 200}px;animation:emerge 2.4s cubic-bezier(.2,.7,.2,1) both}}
.sway{{transform-origin:{mx}px {my - 330}px;animation:sway 7s 2.4s ease-in-out infinite}}
.eye{{opacity:0;animation:ignite .8s 1.6s forwards,eye 3.2s 2.4s ease-in-out infinite}}
.draw{{stroke-dasharray:1;stroke-dashoffset:1;animation:draw 2.6s .4s ease-in-out forwards}}
.circle{{animation:spin 50s 3s linear infinite;transform-origin:{mx}px {ccy}px}}.circle2{{animation:spin 30s 3s linear infinite reverse;transform-origin:{mx}px {ccy}px}}
.rune{{opacity:.15;animation:rune 3.6s 2.6s ease-in-out infinite}}
.orbit{{transform-origin:{mx}px {my}px;animation:spin 6s linear infinite}}.o2{{animation-duration:9s;animation-direction:reverse}}
.zap{{opacity:0;animation:zap 5s infinite}}
.sky{{opacity:0;animation:skyzap 9s 3s infinite}}
.p{{animation:rise 7s ease-in infinite;opacity:0}}
.aura{{animation:aura 4s ease-in-out infinite;transform-origin:{mx}px {my}px}}
@keyframes drift{{to{{transform:translateX(-200px)}}}}
@keyframes flick{{0%,100%{{opacity:.9}}40%{{opacity:.5}}42%{{opacity:.95}}70%{{opacity:.7}}}}
@keyframes emerge{{from{{opacity:0;transform:translateY(60px) scale(.92);filter:brightness(.2)}}to{{opacity:1;transform:none;filter:none}}}}
@keyframes sway{{50%{{transform:skewX(1.2deg)}}}}
@keyframes ignite{{0%{{opacity:0}}40%{{opacity:1;filter:brightness(2.5)}}100%{{opacity:1}}}}
@keyframes eye{{50%{{opacity:.5}}}}
@keyframes draw{{to{{stroke-dashoffset:0}}}}
@keyframes spin{{to{{transform:rotate(360deg)}}}}
@keyframes rune{{0%,100%{{opacity:.15}}12%{{opacity:1}}30%{{opacity:.15}}}}
@keyframes zap{{0%,100%{{opacity:0}}2%{{opacity:1}}4%{{opacity:.2}}6%{{opacity:.9}}10%{{opacity:0}}}}
@keyframes skyzap{{0%,100%{{opacity:0}}1%{{opacity:.5}}3%{{opacity:0}}5%{{opacity:.35}}8%{{opacity:0}}}}
@keyframes rise{{10%{{opacity:.9}}100%{{transform:translateY(-600px);opacity:0}}}}
@keyframes aura{{50%{{opacity:.55;transform:scale(1.08)}}}}"""
    defs = """
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#020403"/><stop offset=".7" stop-color="#0a1a10"/><stop offset="1" stop-color="#12301d"/></linearGradient>
<radialGradient id="moon"><stop offset="0" stop-color="#e8f5e9"/><stop offset=".7" stop-color="#b9d8bf"/><stop offset="1" stop-color="#7fa88a"/></radialGradient>
<radialGradient id="mglow"><stop offset="0" stop-color="#b9e8c4" stop-opacity=".35"/><stop offset="1" stop-color="#b9e8c4" stop-opacity="0"/></radialGradient>
<radialGradient id="cl"><stop offset="0" stop-color="#2b3f32" stop-opacity=".9"/><stop offset="1" stop-color="#2b3f32" stop-opacity="0"/></radialGradient>
<radialGradient id="sorc"><stop offset="0" stop-color="#3ddc84" stop-opacity=".55"/><stop offset="1" stop-color="#3ddc84" stop-opacity="0"/></radialGradient>
<linearGradient id="cloak" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#062a16"/><stop offset=".35" stop-color="#1e7a46"/><stop offset=".65" stop-color="#16603a"/><stop offset="1" stop-color="#041d0f"/></linearGradient><radialGradient id="halo"><stop offset="0" stop-color="#3ddc84" stop-opacity=".45"/><stop offset="1" stop-color="#3ddc84" stop-opacity="0"/></radialGradient><radialGradient id="shadowIn" cy="40%"><stop offset="0" stop-color="#0b1a10"/><stop offset="1" stop-color="#000"/></radialGradient><linearGradient id="cloakD" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0f4a29"/><stop offset="1" stop-color="#03140a"/></linearGradient>
<linearGradient id="plate" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#dfe6e2"/><stop offset=".45" stop-color="#8d9893"/><stop offset="1" stop-color="#3c4541"/></linearGradient>
<filter id="gl" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="7" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>"""
    body = ['<rect width="1600" height="900" fill="url(#sky)"/>', '<rect class="sky" width="1600" height="900" fill="#3ddc84"/>']
    body.append("".join(f'<circle cx="{f(r.uniform(0, W))}" cy="{f(r.uniform(0, 500))}" r="{r.uniform(.5, 1.6):.1f}" fill="#cfe8d4" opacity="{r.uniform(.2, .7):.2f}"/>' for _ in range(90)))
    body.append('<circle cx="330" cy="190" r="220" fill="url(#mglow)"/><circle cx="330" cy="190" r="92" fill="url(#moon)"/><circle cx="300" cy="170" r="14" fill="#9cbfa4" opacity=".5"/><circle cx="356" cy="214" r="9" fill="#9cbfa4" opacity=".5"/>')
    body.append(cloud_layer(r, 9, 120, 320, "", 0.7, "fog1"))
    c = ['<path d="M0 900V720C120 690 200 650 300 640S520 620 640 660 820 700 900 760 1000 820 1000 900Z" fill="#030604"/>']
    for x, top, w in [(120, 560, 60), (190, 470, 70), (290, 380, 90), (410, 300, 110), (540, 420, 80), (640, 520, 60), (720, 600, 50)]:
        c.append(f'<rect x="{x}" y="{top}" width="{w}" height="{720 - top}" fill="#050906"/>')
        c.append(f'<path d="M{x - 8} {top}L{x + w / 2} {top - w * 1.6}L{x + w + 8} {top}Z" fill="#050906"/>')
        c.append(f'<path d="M{x + w / 2} {top - w * 1.6}v-30" stroke="#050906" stroke-width="3"/>')
        c.append(windows(r, x + 2, top + 10, w - 4, 720 - top - 40, "#3ddc84", ["lit1", "lit2", "lit3"], 0.13, (6, 14)))
    c.append('<path d="M280 640h480v-60' + "h-20v20" * 12 + "h-20" + 'Z" fill="#050906"/>')
    c.append('<path d="M480 300c0-40 30-50 30-90 0 40 30 50 30 90" fill="#3ddc84" opacity=".7" class="lit1"/>')
    body.append("".join(c))
    body.append(cloud_layer(r, 7, 560, 820, "", 0.8, "fog2"))
    body.append(f'<ellipse class="aura" cx="{mx}" cy="{my + 40}" rx="440" ry="420" fill="url(#sorc)"/>')
    # Sorcerer's circle draws itself, then turns; its marks light up in sequence.
    star = "".join(
        ("M" if k == 0 else "L") + f"{f(mx + 340 * math.cos(math.radians(-90 + 144 * k)))} {f(ccy + 340 * math.sin(math.radians(-90 + 144 * k)))}" for k in range(5)
    ) + "Z"
    runes = "".join(
        f'<path class="rune" d="{r.choice(["M0 -10v20M-6 -4l12 8", "M-6 -10l6 20 6-20", "M0 -10v20l7 -7-7-7", "M-6 10V-10l12 10"])}" '
        f'transform="rotate({i * 15} {mx} {ccy}) translate({mx} {ccy - 360})" style="animation-delay:{2.6 + i * .15:.2f}s"/>'
        for i in range(24)
    )
    body.append(
        f'<g fill="none" stroke="#3ddc84" stroke-width="2" filter="url(#gl)">'
        f'<g class="circle" stroke-opacity=".6"><circle class="draw" pathLength="1" cx="{mx}" cy="{ccy}" r="340"/><circle class="draw" pathLength="1" cx="{mx}" cy="{ccy}" r="380" stroke-dasharray="4 10" style="animation-delay:.9s"/>{runes}</g>'
        f'<g class="circle2" stroke-opacity=".35"><path class="draw" pathLength="1" d="{star}" style="animation-delay:1.2s"/></g></g>'
    )
    # Green energy orbiting the mask.
    body.append(
        f'<g fill="none" stroke="#7dffb4" stroke-linecap="round" filter="url(#gl)">'
        f'<g transform="translate({mx} {my}) scale(1 .32) translate({-mx} {-my})"><circle class="orbit" cx="{mx}" cy="{my}" r="300" stroke-width="4" stroke-dasharray="90 600" stroke-opacity=".8"/></g>'
        f'<g transform="translate({mx} {my}) rotate(60) scale(1 .3) translate({-mx} {-my})"><circle class="orbit o2" cx="{mx}" cy="{my}" r="280" stroke-width="3" stroke-dasharray="60 500" stroke-opacity=".6"/></g></g>'
    )
    # The mask rises out of the dark, eyes ignite, cloak sways.
    body.append(f'<g class="rise"><g><g transform="translate({mx - 300} {my - 300}) scale(1.17)">{masked_figure()}</g></g></g>')
    # Crackling green lightning around the figure.
    zaps = []
    for i, (x0, y0, x1, y1) in enumerate([(mx - 300, my - 240, mx - 180, my - 60), (mx + 310, my - 200, mx + 190, my - 20), (mx - 260, my + 260, mx - 150, my + 120), (mx + 280, my + 250, mx + 170, my + 110)]):
        br = []
        p = bolt(r, x0, y0, x1, y1, 50, 5, br)
        g = "".join(f'<polyline points="{pts(q)}"/>' for q in [p] + br)
        zaps.append(f'<g class="zap" style="animation-delay:{2.8 + i * 1.25:.2f}s" fill="none" stroke-linejoin="round"><g stroke="#3ddc84" stroke-width="8" filter="url(#gl)">{g}</g><g stroke="#eafff2" stroke-width="2">{g}</g></g>')
    body.append("".join(zaps))
    body.append("".join(
        f'<circle class="p" cx="{f(r.uniform(600, 1500))}" cy="{f(r.uniform(820, 960))}" r="{r.uniform(2, 5):.1f}" fill="#3ddc84" filter="url(#gl)" style="animation-delay:-{r.uniform(0, 7):.1f}s"/>'
        for _ in range(22)
    ))
    still = ".draw{stroke-dashoffset:0}.eye{opacity:1}.rune{opacity:.7}.p{opacity:.6}"
    return svg("A gothic castle under a pale moon; a hooded sorcerer rises in a circle of green sorcery", style, defs, "".join(body), still)


# ─────────────── Header logos (full colour, animated) ───────────────
def ironman_logo():
    style = reactor_css(256, 256) + """
.core{transform-origin:256px 256px;animation:core 2.4s ease-in-out infinite}
@keyframes core{50%{opacity:.8;transform:scale(1.1)}}"""
    defs = REACTOR_DEFS + """<linearGradient id="rim" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ff6a5c"/><stop offset=".5" stop-color="#b3241e"/><stop offset="1" stop-color="#ffd98a"/></linearGradient>"""
    body = '<rect x="12" y="12" width="488" height="488" rx="112" fill="#0e0f13" stroke="url(#rim)" stroke-width="24"/>' + reactor(256, 256, 1.02, "l")
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><title>Reactor emblem</title><style>{style}@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style><defs>{defs}</defs>{body}</svg>\n'


def doom_logo():
    style = """
.eye{animation:eye 2.8s ease-in-out infinite}
.aura{transform-origin:256px 300px;animation:aura 3.2s ease-in-out infinite}
@keyframes eye{50%{opacity:.45}}
@keyframes aura{50%{opacity:.5;transform:scale(1.08)}}"""
    defs = """<linearGradient id="rim" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#c9d2cd"/><stop offset=".5" stop-color="#59625d"/><stop offset="1" stop-color="#1e7a46"/></linearGradient>
<radialGradient id="aura" cy="60%"><stop offset="0" stop-color="#3ddc84" stop-opacity=".7"/><stop offset="1" stop-color="#3ddc84" stop-opacity="0"/></radialGradient>
<linearGradient id="cloak" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#062a16"/><stop offset=".35" stop-color="#2a9a5c"/><stop offset=".65" stop-color="#1e7a46"/><stop offset="1" stop-color="#041d0f"/></linearGradient><radialGradient id="halo"><stop offset="0" stop-color="#3ddc84" stop-opacity=".45"/><stop offset="1" stop-color="#3ddc84" stop-opacity="0"/></radialGradient><radialGradient id="shadowIn" cy="40%"><stop offset="0" stop-color="#0b1a10"/><stop offset="1" stop-color="#000"/></radialGradient><linearGradient id="cloakD" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0f4a29"/><stop offset="1" stop-color="#03140a"/></linearGradient>
<linearGradient id="plate" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#eef3f0"/><stop offset=".45" stop-color="#97a29d"/><stop offset="1" stop-color="#3c4541"/></linearGradient>
<filter id="gl" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="9" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>"""
    body = (
        '<rect x="12" y="12" width="488" height="488" rx="112" fill="#070b08" stroke="url(#rim)" stroke-width="24"/>'
        '<ellipse class="aura" cx="256" cy="300" rx="220" ry="200" fill="url(#aura)"/>'
        f'<g transform="translate(-64 -30) scale(1.25)">{masked_figure()}</g>'
    )
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><title>Hooded sorcerer emblem</title><style>{style}@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style><defs>{defs}</defs>{body}</svg>\n'


# ─────────────── CAPTAIN AMERICA: shield at dawn ───────────────
# An original heraldic shield (starred chief over stripes), not the film's round shield.


def star(cx, cy, ro, ri):
    return "M" + "L".join(
        f"{f(cx + (ro if k % 2 == 0 else ri) * math.cos(math.radians(-90 + 36 * k)))} {f(cy + (ro if k % 2 == 0 else ri) * math.sin(math.radians(-90 + 36 * k)))}"
        for k in range(10)
    ) + "Z"


SHIELD_DEFS = """
<radialGradient id="steelS" cx="35%" cy="30%" r="80%"><stop offset="0" stop-color="#f4f7fb"/><stop offset=".5" stop-color="#a8b3c4"/><stop offset="1" stop-color="#4b5570"/></radialGradient>
<linearGradient id="rimS" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset=".5" stop-color="#8d99b3"/><stop offset="1" stop-color="#39425a"/></linearGradient>
<linearGradient id="navyS" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#2f56c4"/><stop offset="1" stop-color="#0f2160"/></linearGradient>
<linearGradient id="redS" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ff6b73"/><stop offset=".5" stop-color="#d0283a"/><stop offset="1" stop-color="#7d0f1c"/></linearGradient>
<linearGradient id="shine" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".55"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
<radialGradient id="dome" cx="34%" cy="28%" r="75%"><stop offset="0" stop-color="#fff" stop-opacity=".45"/><stop offset=".35" stop-color="#fff" stop-opacity=".08"/><stop offset=".75" stop-color="#000" stop-opacity=".05"/><stop offset="1" stop-color="#000" stop-opacity=".45"/></radialGradient>
<linearGradient id="edge" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#2a3045"/><stop offset=".5" stop-color="#7d889f"/><stop offset="1" stop-color="#1c2131"/></linearGradient>"""

TILT_CSS = """<style>.tilt{transform-box:view-box;animation:tilt 7s ease-in-out infinite}
.thick{animation:thick 7s ease-in-out infinite}
.spec{animation:spec 7s ease-in-out infinite}
@keyframes tilt{0%,100%{transform:scaleX(1)}25%{transform:scaleX(.8) skewY(-3deg)}75%{transform:scaleX(.8) skewY(3deg)}}
@keyframes thick{0%,100%{transform:translateX(0) scaleX(1)}25%{transform:translateX(16px) scaleX(.8)}75%{transform:translateX(-16px) scaleX(.8)}}
@keyframes spec{0%,100%{transform:translate(0,0)}25%{transform:translate(-30px,6px)}75%{transform:translate(30px,-6px)}}
@media (prefers-reduced-motion:reduce){.tilt,.thick,.spec{animation:none}}</style>"""


def shield_art(uid):
    """Original round shield, radius 170, centred on 0,0: silver rim, navy band with a ring of stars,
    brushed-steel centre engraved with a sunburst, raised red star edged in silver."""
    ring_stars = "".join(
        f'<path d="{star(155 * 0 + 0, -134, 9, 3.8)}" fill="#f6f8fc" transform="rotate({i * 360 / 16:.1f})"/>' for i in range(16)
    )
    burst = "".join(f'<path d="M0 0L{f(108 * math.cos(math.radians(a)))} {f(108 * math.sin(math.radians(a)))}" />' for a in range(0, 360, 10))
    brushed = "".join(f'<circle r="{rr}"/>' for rr in range(14, 112, 7))
    return (
        TILT_CSS
        + f'<clipPath id="sh{uid}"><circle r="170"/></clipPath>'
        # rim thickness, seen as the shield tilts
        '<g class="thick"><circle r="170" fill="url(#edge)" transform="translate(10 6)"/></g>'
        '<g class="tilt">'
        '<circle r="170" fill="url(#rimS)"/>'
        '<circle r="152" fill="url(#navyS)" stroke="#0a1640" stroke-width="3"/>'
        f"{ring_stars}"
        '<circle r="116" fill="url(#steelS)" stroke="#39425a" stroke-width="3"/>'
        f'<g fill="none" stroke="#39425a" stroke-opacity=".12">{brushed}</g>'
        f'<g stroke="#39425a" stroke-opacity=".28" stroke-width="2">{burst}</g>'
        f'<path d="{star(0, 4, 92, 37)}" fill="#f4f7fb" stroke="#39425a" stroke-width="2"/>'
        f'<path d="{star(0, 4, 80, 32)}" fill="url(#redS)"/>'
        f'<path d="{star(0, 4, 80, 32)}" fill="none" stroke="#fff" stroke-opacity=".35" stroke-width="2" transform="translate(-2 -2)"/>'
        '<path d="M-150 -60A160 160 0 0 1 60 -158" fill="none" stroke="#fff" stroke-opacity=".5" stroke-width="5" stroke-linecap="round"/>'
        # domed lighting and a moving specular highlight
        '<circle r="170" fill="url(#dome)"/>'
        '<g class="spec"><ellipse cx="-62" cy="-78" rx="46" ry="22" fill="#fff" opacity=".35" transform="rotate(-35 -62 -78)"/></g>'
        f'<g clip-path="url(#sh{uid})"><rect class="shine" x="-300" y="-200" width="90" height="400" fill="url(#shine)" transform="skewX(-20)"/></g>'
        '<circle r="168" fill="none" stroke="#fff" stroke-opacity=".5" stroke-width="2"/>'
        "</g>"
    )


def captain():
    r = random.Random(17)
    sx, sy = 1000, 420
    style = f"""
.rays{{transform-origin:{sx}px {sy}px;animation:spin 80s linear infinite}}
.land{{animation:land 1.1s cubic-bezier(.55,0,.75,.3) both}}
.float{{animation:float 5s 1.4s ease-in-out infinite}}
.boom{{transform-origin:{sx}px {sy + 190}px;opacity:0;animation:boom 1.2s 1.05s ease-out forwards}}
.dust{{opacity:0;animation:dust 1.6s 1.05s ease-out forwards}}
.shine{{animation:shine 6s 2s ease-in-out infinite}}
.tw1{{animation:tw 3s infinite}}.tw2{{animation:tw 5s 1s infinite}}
.beam{{animation:beam 10s ease-in-out infinite alternate}}.bm2{{animation-delay:-5s}}
.glint{{transform-origin:{sx}px {sy - 170}px;animation:glint 6s 2.2s ease-in-out infinite;opacity:0}}
@keyframes spin{{to{{transform:rotate(360deg)}}}}
@keyframes land{{from{{transform:translateY(-760px)}}to{{transform:none}}}}
@keyframes float{{50%{{transform:translateY(-12px)}}}}
@keyframes boom{{0%{{opacity:.9;transform:scale(.2,.06)}}100%{{opacity:0;transform:scale(2.4,.5)}}}}
@keyframes dust{{0%{{opacity:.9;transform:none}}100%{{opacity:0;transform:translateY(-60px) scale(1.6)}}}}
@keyframes shine{{0%{{transform:skewX(-20deg) translateX(0)}}35%,100%{{transform:skewX(-20deg) translateX(700px)}}}}
@keyframes tw{{50%{{opacity:.2}}}}
@keyframes beam{{from{{transform:rotate(-10deg)}}to{{transform:rotate(10deg)}}}}
@keyframes glint{{0%,100%{{opacity:0;transform:scale(.3) rotate(0)}}8%{{opacity:1;transform:scale(1) rotate(45deg)}}16%{{opacity:0;transform:scale(.3) rotate(90deg)}}}}"""
    defs = """
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#040919"/><stop offset=".5" stop-color="#0f2152"/><stop offset=".8" stop-color="#4a2350"/><stop offset="1" stop-color="#c2573a"/></linearGradient>
<radialGradient id="sun" cx="50%" cy="100%" r="60%"><stop offset="0" stop-color="#ffd9a0" stop-opacity=".9"/><stop offset=".4" stop-color="#ff7a59" stop-opacity=".35"/><stop offset="1" stop-color="#ff7a59" stop-opacity="0"/></radialGradient>
<radialGradient id="halo"><stop offset="0" stop-color="#cfe0ff" stop-opacity=".25"/><stop offset=".5" stop-color="#5b8cff" stop-opacity=".1"/><stop offset="1" stop-color="#5b8cff" stop-opacity="0"/></radialGradient>
<linearGradient id="navy" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a4cb0"/><stop offset="1" stop-color="#14286b"/></linearGradient>
<linearGradient id="rim" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset=".5" stop-color="#9aa6bd"/><stop offset="1" stop-color="#4b5570"/></linearGradient>
""" + SHIELD_DEFS + """<linearGradient id="beam" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#cfe0ff" stop-opacity=".22"/><stop offset="1" stop-color="#cfe0ff" stop-opacity="0"/></linearGradient>
<radialGradient id="dustg"><stop offset="0" stop-color="#d9c7b0" stop-opacity=".7"/><stop offset="1" stop-color="#d9c7b0" stop-opacity="0"/></radialGradient>
<filter id="gl" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="6" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>"""
    body = ['<rect width="1600" height="900" fill="url(#sky)"/>', '<rect width="1600" height="900" fill="url(#sun)"/>']
    body.append("".join(f'<circle class="tw{r.randint(1, 2)}" cx="{f(r.uniform(0, W))}" cy="{f(r.uniform(0, 420))}" r="{r.uniform(.6, 1.8):.1f}" fill="#fff" opacity="{r.uniform(.3, .8):.2f}"/>' for _ in range(110)))
    rays = "".join(
        f'<path d="M{sx} {sy}L{f(sx + 1400 * math.cos(math.radians(a)))} {f(sy + 1400 * math.sin(math.radians(a)))}L{f(sx + 1400 * math.cos(math.radians(a + 6)))} {f(sy + 1400 * math.sin(math.radians(a + 6)))}Z"/>'
        for a in range(0, 360, 15)
    )
    body.append(f'<g class="rays" fill="#fff" opacity=".025">{rays}</g>')
    body.append(f'<path class="beam" style="transform-origin:420px 900px" d="M420 900 360 0h120Z" fill="url(#beam)"/><path class="beam bm2" style="transform-origin:1480px 900px" d="M1480 900 1420 0h120Z" fill="url(#beam)"/>')
    # Skyline at dawn.
    x, city = -20, []
    while x < W + 20:
        w = r.uniform(50, 140)
        h = r.uniform(90, 260)
        city.append(f'<rect x="{f(x)}" y="{f(H - h)}" width="{f(w)}" height="{f(h)}"/>')
        city.append(windows(r, x, H - h, w, h, "#ffd38a", ["tw1", "tw2"], .08, (5, 8)))
        x += w + r.uniform(0, 12)
    body.append('<path d="M690 900V780H760V740C760 700 800 676 840 676S920 700 920 740V780H990V900Z M840 676V640" fill="#0a0f24" stroke="#0a0f24" stroke-width="4"/>')
    body.append('<g fill="#0a0f24">' + "".join(city) + "</g>")
    body.append(f'<circle cx="{sx}" cy="{sy}" r="360" fill="url(#halo)"/>')
    # Landing shockwave and dust.
    body.append(f'<ellipse class="boom" cx="{sx}" cy="{sy + 190}" rx="300" ry="300" fill="none" stroke="#e8f0ff" stroke-width="6"/>')
    body.append("".join(f'<circle class="dust" cx="{f(sx + dx)}" cy="{sy + 200}" r="{f(rr)}" fill="url(#dustg)"/>' for dx, rr in [(-180, 70), (-90, 90), (0, 80), (90, 95), (190, 70)]))
    # The shield lands, then floats; light sweeps across it and the star glints.
    body.append(f'<g class="land"><g class="float"><g filter="url(#gl)" transform="translate({sx} {sy}) scale(1.3)">{shield_art("a")}</g>'
                f'<path class="glint" d="M{sx} {sy - 220}l10 50 50 10-50 10-10 50-10-50-50-10 50-10Z" fill="#fff"/></g></g>')
    still = ".boom,.dust,.glint{opacity:0}"
    return svg("A round steel shield with a red star lands at dawn above a city skyline", style, defs, "".join(body), still)


def captain_logo():
    style = """
.shine{animation:shine 4s 1s ease-in-out infinite}
.glint{transform-origin:256px 100px;animation:glint 4s 1.4s ease-in-out infinite;opacity:0}
@keyframes shine{0%{transform:skewX(-20deg) translateX(0)}40%,100%{transform:skewX(-20deg) translateX(700px)}}
@keyframes glint{0%,100%{opacity:0;transform:scale(.3)}10%{opacity:1;transform:scale(1) rotate(45deg)}20%{opacity:0;transform:scale(.3)}}"""
    defs = """<linearGradient id="tile" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#e8edf7"/><stop offset=".5" stop-color="#8d99b3"/><stop offset="1" stop-color="#c8283a"/></linearGradient>
<linearGradient id="navy" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a4cb0"/><stop offset="1" stop-color="#14286b"/></linearGradient>
<linearGradient id="rim" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset=".5" stop-color="#9aa6bd"/><stop offset="1" stop-color="#4b5570"/></linearGradient>
""" + SHIELD_DEFS + """<radialGradient id="halo"><stop offset="0" stop-color="#5b8cff" stop-opacity=".6"/><stop offset="1" stop-color="#5b8cff" stop-opacity="0"/></radialGradient>"""
    body = (
        '<rect x="12" y="12" width="488" height="488" rx="112" fill="#08102a" stroke="url(#tile)" stroke-width="24"/>'
        '<circle cx="256" cy="256" r="220" fill="url(#halo)"/>'
        f'<g transform="translate(256 256) scale(1.22)">{shield_art("b")}</g>'
        '<path class="glint" d="M256 56l8 40 40 8-40 8-8 40-8-40-40-8 40-8Z" fill="#fff"/>'
    )
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><title>Star shield emblem</title><style>{style}@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}.glint{{opacity:0}}}}</style><defs>{defs}</defs>{body}</svg>\n'


# ─────────────── SPIDER-MAN: the city at night ───────────────
def spiderman():
    r = random.Random(9)
    style = """
.web{fill:none;stroke-dasharray:2400;stroke-dashoffset:2400;animation:draw 2.8s ease-out forwards}
.rings{animation-delay:.7s}
.bob{animation:bob 3.4s ease-in-out infinite}
.w1{animation:tw 5s infinite}.w2{animation:tw 7s 2s infinite}.w3{opacity:.85}
.beam{transform-origin:1180px 900px;animation:sweep 9s ease-in-out infinite alternate}
@keyframes draw{to{stroke-dashoffset:0}}
@keyframes bob{50%{transform:translateY(-40px)}}
@keyframes tw{50%{opacity:.2}}
@keyframes sweep{from{transform:rotate(-14deg)}to{transform:rotate(12deg)}}"""
    defs = """
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#04060f"/><stop offset=".6" stop-color="#101a3c"/><stop offset="1" stop-color="#2a1f4a"/></linearGradient>
<radialGradient id="moon"><stop offset="0" stop-color="#fff8e1"/><stop offset=".8" stop-color="#ffe9a8"/><stop offset="1" stop-color="#f6c85f"/></radialGradient>
<radialGradient id="mglow"><stop offset="0" stop-color="#ffe9a8" stop-opacity=".3"/><stop offset="1" stop-color="#ffe9a8" stop-opacity="0"/></radialGradient>
<pattern id="dots" width="10" height="10" patternUnits="userSpaceOnUse"><circle cx="5" cy="5" r="2.2" fill="#e62429"/></pattern>
<radialGradient id="fade" cx="100%" cy="100%" r="80%"><stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>
<mask id="corner"><rect width="1600" height="900" fill="url(#fade)"/></mask>
<linearGradient id="beam" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#cfe0ff" stop-opacity=".25"/><stop offset="1" stop-color="#cfe0ff" stop-opacity="0"/></linearGradient>
<filter id="gl" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="6" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>"""
    body = ['<rect width="1600" height="900" fill="url(#sky)"/>']
    body.append("".join(f'<circle cx="{f(r.uniform(0, W))}" cy="{f(r.uniform(0, 450))}" r="{r.uniform(.5, 1.5):.1f}" fill="#fff" opacity="{r.uniform(.2, .7):.2f}"/>' for _ in range(80)))
    body.append('<circle cx="1240" cy="230" r="260" fill="url(#mglow)"/><circle cx="1240" cy="230" r="120" fill="url(#moon)"/>')
    body.append('<path class="beam" d="M1180 900 1120 0h120Z" fill="url(#beam)"/>')
    # Three layers of skyline, far to near, with lit windows.
    for layer, (col, hmin, hmax, dens) in enumerate([("#1a2350", 180, 380, .1), ("#0f1631", 220, 480, .09), ("#070b19", 160, 360, .13)]):
        x, out = -30, []
        while x < W + 30:
            w = r.uniform(60, 150)
            h = r.uniform(hmin, hmax)
            top = H - h
            out.append(f'<rect x="{f(x)}" y="{f(top)}" width="{f(w)}" height="{f(h)}"/>')
            if r.random() < .25:
                out.append(f'<path d="M{f(x + w / 2)} {f(top)}v-{f(r.uniform(30, 90))}" stroke="{col}" stroke-width="4"/>')
            if r.random() < .2:
                out.append(f'<path d="M{f(x + w * .2)} {f(top)}v-14h24v14Z M{f(x + w * .2 + 2)} {f(top - 14)}l10-12 10 12Z"/>')
            if layer:
                out.append(windows(r, x, top, w, h, "#ffd23f", ["w1", "w2", "w3"], dens, (5, 8)))
            x += w + r.uniform(0, 14)
        body.append(f'<g fill="{col}">{"".join(out)}</g>')
    body.append('<rect width="1600" height="900" fill="url(#dots)" mask="url(#corner)" opacity=".28"/>')
    # Web from the top-left corner.
    cx, cy = -30, -30
    angles = [math.radians(a) for a in range(4, 90, 9)]
    spokes = "".join(f"M{cx} {cy}L{f(cx + 1500 * math.cos(a))} {f(cy + 1500 * math.sin(a))}" for a in angles)
    rings = ""
    for rad in range(120, 1000, 105):
        p = [(cx + rad * math.cos(a), cy + rad * math.sin(a)) for a in angles]
        d = f"M{f(p[0][0])} {f(p[0][1])}"
        for (x0, y0), (x1, y1) in zip(p, p[1:]):
            mx, my = (x0 + x1) / 2, (y0 + y1) / 2
            d += f"Q{f(mx + (cx - mx) * .07)} {f(my + (cy - my) * .07)} {f(x1)} {f(y1)}"
        rings += d
    body.append(f'<g stroke="#e8ecf7" stroke-opacity=".5" stroke-width="2"><path class="web" d="{spokes}"/><path class="web rings" d="{rings}"/></g>')
    # Spider on its thread.
    body.append(
        '<g class="bob"><line x1="1010" y1="-900" x2="1010" y2="300" stroke="#e8ecf7" stroke-opacity=".75" stroke-width="2"/>'
        '<g filter="url(#gl)" transform="translate(890 240) scale(.47)">'
        '<g fill="none" stroke="#e62429" stroke-width="16" stroke-linecap="round" stroke-linejoin="round"><path d="M226 200 150 120 140 40M286 200l76-80 10-80M220 236l-110-36-50-80M292 236l110-36 50-80M220 290l-110 40-40 90M292 290l110 40 40 90M232 330l-62 80v80M280 330l62 80v80"/></g>'
        '<g fill="#e62429"><ellipse cx="256" cy="170" rx="34" ry="40"/><path d="M256 214c40 0 60 40 60 90s-24 100-60 130c-36-30-60-80-60-130s20-90 60-90Z"/></g>'
        '<path d="M256 230v180M226 280h60M232 340h48" stroke="#7a0f12" stroke-width="5"/></g></g>'
    )
    still = ".web{stroke-dashoffset:0}"
    return svg("A city skyline at night under a full moon, a spider hanging from a huge web", style, defs, "".join(body), still)


if __name__ == "__main__":
    for name, fn in [("thor", thor), ("loki", loki), ("ironman", ironman), ("captain", captain), ("doom", doom), ("spiderman", spiderman)]:
        (OUT / name / "hero.svg").write_text(fn())
        print(name, (OUT / name / "hero.svg").stat().st_size, "bytes")
    for name, fn in [("ironman", ironman_logo), ("captain", captain_logo), ("doom", doom_logo)]:
        (OUT / name / "logo.svg").write_text(fn())
        print(name, "logo", (OUT / name / "logo.svg").stat().st_size, "bytes")
