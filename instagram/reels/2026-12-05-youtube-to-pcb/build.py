"""Reel: 'POV: you're surrounded by people who build.' Rithik (Cohort 6) learns PCB design (Hub posts, 27-29 Nov 2026).
Usage: python3 build.py <work_dir> <img_dir> [check t1 t2 ...]"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3] / "content-kit" / "reels"))
R = pathlib.Path(sys.argv.pop(1)); IMG = sys.argv.pop(1)
from kit import A, mark, page, run

SC = [("hook", 0.0, 2.8), ("s1", 2.8, 6.6), ("s2", 6.6, 10.4), ("s3", 10.4, 14.6),
      ("quote", 14.6, 18.4), ("cta", 18.4, 22.4)]
S = {n: (a, b) for n, a, b in SC}
css = """
.tw{font-size:120px;line-height:124px;font-weight:800;letter-spacing:-.045em}
.big{font-size:104px;line-height:108px;font-weight:800;letter-spacing:-.04em;margin-top:50px}
.sub{margin-top:46px;font-size:54px;line-height:68px;font-weight:500}
.q{font-size:110px;line-height:116px;font-weight:800;letter-spacing:-.04em}
"""
def bg(theme):
    if theme == "forest": return f'<div class="bg">{mark(1100,"white")}</div>'
    if theme == "gold": return f'<div class="bg" style="opacity:.12">{mark(1100,"inkm")}</div>'
    return ""
def lines(a, ws, step=0.25, start=0.2):
    return "".join(f'<span {A(a+start+step*i,"up",0.4)} style="display:block">{w}</span>' for i, w in enumerate(ws))

body = []
a, b = S["hook"]
body.append(f'''<section class="sc cream" id="hook" data-s="{a}" data-e="{b}">
  <div {A(a,'pop',0.3)}><span class="pill" style="background:var(--gold);color:var(--ink)">POV</span></div>
  <p class="tw forest-t" style="margin-top:60px">{lines(a, ["You're surrounded", "by people", "who build."], 0.3, 0.05)}</p>
</section>''')
a, b = S["s1"]
body.append(f'''<section class="sc forest" id="s1" data-s="{a}" data-e="{b}">{bg("forest")}
  <img {A(a,'pop',0.45)} class="photo" src="file://{IMG}/rithik.png">
  <p class="big">{lines(a, ["Rithik joined", "Cohort 6."], 0.25, 0.4)}</p>
  <p {A(a+1.4,'up',0.45)} class="sub">Then he opened YouTube and started learning PCB design.</p>
</section>''')
a, b = S["s2"]
body.append(f'''<section class="sc gold" id="s2" data-s="{a}" data-e="{b}">{bg("gold")}
  <div {A(a,'fade',0.3)}><span class="pill">The shortcut</span></div>
  <p class="big">{lines(a, ["He didn't", "learn alone."])}</p>
  <p {A(a+1.2,'up',0.45)} class="sub">He asked Sujay, a senior in the community, how to learn it the right way.</p>
</section>''')
a, b = S["s3"]
body.append(f'''<section class="sc cream" id="s3" data-s="{a}" data-e="{b}">
  <div {A(a,'fade',0.3)}><span class="pill">In his second week</span></div>
  <p class="big forest-t">{lines(a, ["He can design", "a one-layer PCB", "in Altium."])}</p>
  <p {A(a+1.5,'up',0.45)} class="sub">Next up: thermal spacing and multi-layer boards.</p>
</section>''')
a, b = S["quote"]
body.append(f'''<section class="sc forest" id="quote" data-s="{a}" data-e="{b}">{bg("forest")}
  <p class="q">{lines(a, ["“A bold", "attempt is", "<span class=gold-t>half success.”</span>"], 0.3, 0.1)}</p>
  <p {A(a+1.4,'fade',0.4)} class="lede" style="margin-top:50px">Rithik</p>
</section>''')
a, b = S["cta"]
body.append(f'''<section class="sc gold" id="cta" data-s="{a}" data-e="{b}">{bg("gold")}
  <h2 style="font-size:116px;line-height:114px"><div {A(a+0.1,'up',0.4)}>Find the people</div><div {A(a+0.35,'up',0.4)}>who build.</div></h2>
  <p {A(a+0.9,'up',0.4)} class="lede" style="margin-top:44px;font-size:52px;line-height:64px">Our next 30-day cohort starts Monday, Dec 7. Join at app.teedians.in</p>
  <div {A(a+1.5,'fade',0.4)} style="margin-top:90px;display:flex;align-items:center;gap:26px">{mark(96,'inkm')}<div><div style="font-size:42px;font-weight:700">Teedians Community</div><div style="font-size:32px;font-weight:500;opacity:.85;margin-top:6px">Your college seniors, a little ahead</div></div></div>
</section>''')
page(R, SC, "\n".join(body), css)
run(R, SC, "reel")
