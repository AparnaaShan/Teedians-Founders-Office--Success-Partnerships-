"""Reel: November at Teedians, monthly highlights. Numbers from the Teedians Hub, 1 to 30 Nov 2026."""
import sys, pathlib
sys.path.insert(0, "/home/claude/teedians-founders-office--success-partnerships-/content-kit/reels")
from kit import A, mark, page, run

R = pathlib.Path("/home/claude/reels/nov")
IMG = "/home/claude/monthly/img"
SC = [("open", 0.0, 2.4), ("s0", 2.4, 3.7), ("s1", 3.7, 5.0), ("s2", 5.0, 6.3),
      ("hosts", 6.3, 8.4), ("builds", 8.4, 11.0), ("quote", 11.0, 13.6), ("off", 13.6, 16.2), ("cta", 16.2, 19.2)]
S = {n: (a, b) for n, a, b in SC}
css = """
.stat{font-size:330px;line-height:290px;font-weight:800;letter-spacing:-.06em}
.forest .stat{color:var(--gold)}.cream .stat{color:var(--forest)}.gold .stat{color:var(--ink)}
.sl{margin-top:40px;font-size:72px;line-height:80px;font-weight:700;letter-spacing:-.03em}
.tw{font-size:112px;line-height:116px;font-weight:800;letter-spacing:-.045em}
.mosaic{display:grid;grid-template-columns:repeat(3,1fr);gap:18px;margin-top:60px}
.mosaic img{width:100%;aspect-ratio:1;object-fit:cover;border-radius:28px;display:block}
.bl2{margin-top:56px;display:grid;gap:26px}
.bl2 div{background:#fff;color:var(--ink);border-radius:28px;padding:30px 36px;font-size:46px;line-height:56px;font-weight:600}
.bl2 b{color:var(--forest)}
.hr{margin-top:50px;height:760px;border-radius:36px;overflow:hidden}
.hr img{width:100%;height:100%;object-fit:cover;object-position:62% 18%;display:block}
.q{font-size:104px;line-height:110px;font-weight:800;letter-spacing:-.04em}
"""
body = []
a, b = S["open"]
faces = ["navin", "niranjana", "selladurai", "rithik", "vidhya", "sairam"]
body.append(f'''<section class="sc forest" id="open" data-s="{a}" data-e="{b}"><div class="bg">{mark(1100,'white')}</div>
  <div><span class="pill">Teedians · November 2026</span></div>
  <p class="tw" style="margin-top:60px">November,<br><span class="gold-t">in 20 seconds.</span></p>
  <div class="mosaic" style="grid-template-columns:repeat(6,1fr);gap:12px;margin-top:70px">{"".join(f'<img {A(a+0.06*k,"pop",0.3)} src="file://{IMG}/{f}.png">' for k, f in enumerate(faces))}</div>
</section>''')
for i, (n, line, theme) in enumerate([(54, "students applied to join", "cream"), (3, "new cohorts started", "gold"), (3, "new Teedians graduated", "forest")]):
    a, b = S[f"s{i}"]
    bg = "" if theme == "cream" else f'<div class="bg"{" style=opacity:.12" if theme == "gold" else ""}>{mark(1100, "white" if theme == "forest" else "inkm")}</div>'
    body.append(f'''<section class="sc {theme}" id="s{i}" data-s="{a}" data-e="{b}">{bg}
  <div {A(a,'pop',0.3)} class="stat" data-count="{a:.3f},{a+0.6:.3f},{n}">0</div>
  <p {A(a+0.1,'up',0.3)} class="sl">{line}</p>
</section>''')
a, b = S["hosts"]
body.append(f'''<section class="sc cream" id="hosts" data-s="{a}" data-e="{b}">
  <p {A(a,'up',0.35)} class="tw" style="font-size:104px;line-height:108px">Students<br><span class="forest-t">ran the room.</span></p>
  <div class="bl2">
    <div {A(a+0.3,'up',0.35)}><b>Navin</b> hosted a student-run GD</div>
    <div {A(a+0.5,'up',0.35)}><b>Niranjana</b> hosted Tea Kadai Talks</div>
    <div {A(a+0.7,'up',0.35)}><b>Glory</b> hosted Showcase Day</div>
  </div>
</section>''')
a, b = S["builds"]
body.append(f'''<section class="sc forest" id="builds" data-s="{a}" data-e="{b}"><div class="bg">{mark(1100,'white')}</div>
  <p {A(a,'up',0.35)} class="tw" style="font-size:104px;line-height:108px">Built between<br><span class="gold-t">classes.</span></p>
  <div class="bl2">
    <div {A(a+0.3,'up',0.35)}><b>Sensai:</b> YouTube video in, course out</div>
    <div {A(a+0.55,'up',0.35)}><b>A scam-call detector</b> that runs offline</div>
    <div {A(a+0.8,'up',0.35)}><b>A 3D map</b> of a 300-acre campus</div>
    <div {A(a+1.05,'up',0.35)}><b>A first PCB,</b> learned from YouTube</div>
  </div>
</section>''')
a, b = S["quote"]
body.append(f'''<section class="sc gold" id="quote" data-s="{a}" data-e="{b}"><div class="bg" style="opacity:.12">{mark(1100,'inkm')}</div>
  <p class="q"><span {A(a,'up',0.35)} style="display:block">“Use AI to</span><span {A(a+0.25,'up',0.35)} style="display:block">sharpen your</span><span {A(a+0.5,'up',0.35)} style="display:block">thinking.</span><span {A(a+0.85,'up',0.35)} style="display:block">Not to skip it.”</span></p>
  <div {A(a+1.2,'fade',0.4)} style="margin-top:60px;display:flex;align-items:center;gap:28px"><img src="file://{IMG}/sairam.png" style="width:150px;height:150px;border-radius:50%;object-fit:cover"><div style="font-size:44px;line-height:54px;font-weight:600">Sairam Durairajan<br><span style="font-weight:500;font-size:38px">IIT Madras</span></div></div>
</section>''')
a, b = S["off"]
body.append(f'''<section class="sc cream" id="off" data-s="{a}" data-e="{b}">
  <p {A(a,'up',0.35)} class="tw" style="font-size:96px;line-height:100px">And off campus:</p>
  <div class="hr" {A(a+0.2,'pop',0.4)}><img src="file://{IMG}/hratn.jpg"></div>
  <p {A(a+0.7,'up',0.35)} class="sl" style="font-size:58px;line-height:68px">HRATN Conclave. HR Force is back. Talks with 2 new colleges.</p>
</section>''')
a, b = S["cta"]
body.append(f'''<section class="sc forest" id="cta" data-s="{a}" data-e="{b}"><div class="bg">{mark(1100,'white')}</div>
  <p {A(a+0.05,'fade',0.3)}><span class="pill">December</span></p>
  <h2 style="margin-top:60px;font-size:112px;line-height:112px"><div {A(a+0.15,'up',0.4)}>Cohort 7</div><div {A(a+0.4,'up',0.4)} class="gold-t">is live.</div></h2>
  <p {A(a+0.9,'up',0.4)} class="lede" style="margin-top:40px;font-size:50px;line-height:62px">Want in on the next one? app.teedians.in/activities</p>
  <div {A(a+1.4,'fade',0.4)} style="margin-top:80px;display:flex;align-items:center;gap:26px">{mark(96,'white')}<div style="font-size:42px;font-weight:700">Teedians Community</div></div>
</section>''')
page(R, SC, "\n".join(body), css)
run(R, SC, "Teedians_Reel_November_2026")
