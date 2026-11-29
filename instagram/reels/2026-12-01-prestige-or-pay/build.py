"""Reel: 'Prestige or pay?' from the student-run open GD at Tea Kadai Talks (Wed, 25 Nov 2026).
Usage: python3 build.py <work_dir> <img_dir> [check t1 t2 ...]"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3] / "content-kit" / "reels"))
R = pathlib.Path(sys.argv.pop(1)); IMG = sys.argv.pop(1)
from kit import A, mark, page, run

SC = [("hook", 0.0, 2.7), ("pres", 2.7, 6.3), ("pay", 6.3, 9.9), ("twist", 9.9, 14.1),
      ("verdict", 14.1, 18.3), ("who", 18.3, 21.3), ("cta", 21.3, 24.9)]
S = {n: (a, b) for n, a, b in SC}
css = """
.tw{font-size:170px;line-height:160px;font-weight:800;letter-spacing:-.05em}
.side{font-size:120px;line-height:118px;font-weight:800;letter-spacing:-.045em;margin-top:40px}
.sub{margin-top:50px;font-size:56px;line-height:70px;font-weight:500}
.fc{display:flex;gap:30px;margin-top:70px}
.fc img{width:220px;height:220px;border-radius:50%;object-fit:cover;box-shadow:0 0 0 8px #fff}
"""
def bg(theme):
    if theme == "forest": return f'<div class="bg">{mark(1100,"white")}</div>'
    if theme == "gold": return f'<div class="bg" style="opacity:.12">{mark(1100,"inkm")}</div>'
    return ""

body = []
a, b = S["hook"]
body.append(f'''<section class="sc forest" id="hook" data-s="{a}" data-e="{b}">{bg("forest")}
  <div {A(a,'fade',0.25)}><span class="pill">5 students debated this</span></div>
  <p class="tw" style="margin-top:70px"><span {A(a+0.05,'up',0.35)} style="display:block" class="gold-t">Prestige</span><span {A(a+0.4,'up',0.35)} style="display:block">or pay?</span></p>
  <p {A(a+1.2,'up',0.4)} class="lede" style="margin-top:60px;font-size:56px;line-height:68px">What should drive your first job?</p>
</section>''')
a, b = S["pres"]
body.append(f'''<section class="sc cream" id="pres" data-s="{a}" data-e="{b}">
  <div {A(a,'pop',0.35)}><span class="pill">Team Prestige</span></div>
  <p class="side forest-t"><span {A(a+0.2,'up',0.4)} style="display:block">The big</span><span {A(a+0.45,'up',0.4)} style="display:block">brand name.</span></p>
  <p {A(a+1.2,'up',0.45)} class="sub">Better long-term growth, and a network that stays with you.</p>
</section>''')
a, b = S["pay"]
body.append(f'''<section class="sc gold" id="pay" data-s="{a}" data-e="{b}">{bg("gold")}
  <div {A(a,'pop',0.35)}><span class="pill">Team Pay</span></div>
  <p class="side"><span {A(a+0.2,'up',0.4)} style="display:block">The higher</span><span {A(a+0.45,'up',0.4)} style="display:block">startup salary.</span></p>
  <p {A(a+1.2,'up',0.45)} class="sub">Bills are real. Pay meets what you need today.</p>
</section>''')
a, b = S["twist"]
body.append(f'''<section class="sc forest" id="twist" data-s="{a}" data-e="{b}">{bg("forest")}
  <p {A(a,'fade',0.3)} class="lede" style="font-size:56px">Then the room pointed out:</p>
  <p class="side" style="margin-top:50px"><span {A(a+0.4,'up',0.4)} style="display:block">A big name</span><span {A(a+0.65,'up',0.4)} style="display:block">can't promise</span><span {A(a+0.9,'up',0.4)} style="display:block" class="gold-t">you safety.</span></p>
  <p {A(a+1.8,'up',0.45)} class="sub">Layoffs and pulled offers happen at big companies too.</p>
</section>''')
a, b = S["verdict"]
body.append(f'''<section class="sc cream" id="verdict" data-s="{a}" data-e="{b}">
  <div {A(a,'fade',0.3)}><span class="pill">What they landed on</span></div>
  <div class="card" style="margin-top:70px">
    <div {A(a+0.3,'up',0.4)} class="tick"><b></b>Don't choose on the name alone.</div>
    <div {A(a+0.8,'up',0.4)} class="tick"><b></b>Ask how the company treats its people.</div>
    <div {A(a+1.3,'up',0.4)} class="tick"><b></b>Weigh growth against what you need now.</div>
  </div>
</section>''')
a, b = S["who"]
body.append(f'''<section class="sc gold" id="who" data-s="{a}" data-e="{b}">{bg("gold")}
  <h2><div {A(a,'up',0.4)}>Students ran</div><div {A(a+0.25,'up',0.4)}>the whole GD.</div></h2>
  <p {A(a+0.8,'up',0.45)} class="sub">Navin hosted. Sujay, Glory, Vidhya and Shifan made the case.</p>
  <div class="fc" {A(a+1.2,'pop',0.45)}><img src="file://{IMG}/navin.png"><img src="file://{IMG}/vidhya.png"></div>
</section>''')
a, b = S["cta"]
body.append(f'''<section class="sc forest" id="cta" data-s="{a}" data-e="{b}">{bg("forest")}
  <h2 style="font-size:116px;line-height:114px"><div {A(a+0.1,'up',0.4)}>Your take?</div><div {A(a+0.35,'up',0.4)} class="gold-t">Prestige or pay.</div></h2>
  <p {A(a+0.9,'up',0.4)} class="lede" style="margin-top:44px;font-size:52px;line-height:64px">Tell us in the comments. Then come argue it live.</p>
  <div {A(a+1.5,'fade',0.4)} style="margin-top:90px;display:flex;align-items:center;gap:26px">{mark(96,'white')}<div><div style="font-size:42px;font-weight:700">Teedians Community</div><div style="font-size:32px;font-weight:500;opacity:.85;margin-top:6px">Tea Kadai Talks · every Wednesday, 8 PM</div></div></div>
</section>''')
page(R, SC, "\n".join(body), css)
run(R, SC, "reel")
