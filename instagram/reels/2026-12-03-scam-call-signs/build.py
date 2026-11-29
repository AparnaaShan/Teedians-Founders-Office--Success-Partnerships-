"""Reel: '3 signs a call is a scam', from Kumaran's offline scam-call detector (Hub proof of work, 26 Nov 2026).
Usage: python3 build.py <work_dir> <img_dir> [check t1 t2 ...]"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3] / "content-kit" / "reels"))
R = pathlib.Path(sys.argv.pop(1)); IMG = sys.argv.pop(1)
from kit import A, mark, page, run

SC = [("hook", 0.0, 2.7), ("t1", 2.7, 6.3), ("t2", 6.3, 9.9), ("t3", 9.9, 13.5),
      ("build", 13.5, 18.6), ("lesson", 18.6, 22.2), ("cta", 22.2, 25.8)]
S = {n: (a, b) for n, a, b in SC}
css = """
.tw{font-size:132px;line-height:132px;font-weight:800;letter-spacing:-.045em}
.tip{font-size:112px;line-height:114px;font-weight:800;letter-spacing:-.04em;margin-top:40px}
.sub{margin-top:50px;font-size:54px;line-height:68px;font-weight:500}
"""
def bg(theme):
    if theme == "forest": return f'<div class="bg">{mark(1100,"white")}</div>'
    if theme == "gold": return f'<div class="bg" style="opacity:.12">{mark(1100,"inkm")}</div>'
    return ""
def tip(id_, theme, n, title, sub):
    a, b = S[id_]
    numc = "var(--ink)" if theme == "gold" else "var(--gold)"
    tc = ' class="forest-t"' if theme == "cream" else ""
    lines = "".join(f'<span {A(a+0.25+0.25*i,"up",0.4)} style="display:block">{w}</span>' for i, w in enumerate(title))
    return f'''<section class="sc {theme}" id="{id_}" data-s="{a}" data-e="{b}">{bg(theme)}
  <div {A(a,'pop',0.4)} class="num" style="color:{numc}">{n}</div>
  <p class="tip"><span{tc}>{lines}</span></p>
  <p {A(a+1.2,'up',0.45)} class="sub">{sub}</p>
</section>'''

body = []
a, b = S["hook"]
body.append(f'''<section class="sc forest" id="hook" data-s="{a}" data-e="{b}">{bg("forest")}
  <div {A(a,'fade',0.25)}><span class="pill">Send this to your parents</span></div>
  <p class="tw" style="margin-top:70px"><span {A(a+0.05,'up',0.35)} style="display:block">3 signs</span><span {A(a+0.35,'up',0.35)} style="display:block">a call is</span><span {A(a+0.65,'up',0.35)} style="display:block" class="gold-t">a scam.</span></p>
</section>''')
body.append(tip("t1", "cream", "1", ["It's urgent."], "“Do it right now, or else.” Pressure is the first move."))
body.append(tip("t2", "gold", "2", ["Someone", "“official”", "is calling."], "A fake officer, bank or courier. Authority makes you obey."))
body.append(tip("t3", "forest", "3", ["“You're under", "digital arrest.”"], "Real police don't arrest you over a video call. Hang up."))
a, b = S["build"]
body.append(f'''<section class="sc cream" id="build" data-s="{a}" data-e="{b}">
  <div {A(a,'fade',0.3)}><span class="pill">Built by a student</span></div>
  <h2 style="margin-top:60px" class="forest-t"><div {A(a+0.2,'up',0.4)}>Kumaran built</div><div {A(a+0.45,'up',0.4)}>a detector</div><div {A(a+0.7,'up',0.4)}>for these.</div></h2>
  <div class="card" style="margin-top:60px">
    <div {A(a+1.4,'up',0.4)} class="tick"><b></b>Reads a call transcript</div>
    <div {A(a+1.9,'up',0.4)} class="tick"><b></b>Spots all 3 signs</div>
    <div {A(a+2.4,'up',0.4)} class="tick"><b></b>Scores the risk, offline</div>
  </div>
</section>''')
a, b = S["lesson"]
body.append(f'''<section class="sc gold" id="lesson" data-s="{a}" data-e="{b}">{bg("gold")}
  <p {A(a,'fade',0.3)} class="lede" style="font-size:54px">What surprised him:</p>
  <p class="tip" style="margin-top:40px"><span {A(a+0.3,'up',0.4)} style="display:block">Urgency alone</span><span {A(a+0.55,'up',0.4)} style="display:block">isn't a scam.</span></p>
  <p {A(a+1.3,'up',0.45)} class="sub" style="font-weight:700">Urgency plus a threat is.</p>
</section>''')
a, b = S["cta"]
body.append(f'''<section class="sc forest" id="cta" data-s="{a}" data-e="{b}">{bg("forest")}
  <h2 style="font-size:116px;line-height:114px"><div {A(a+0.1,'up',0.4)}>Share this with</div><div {A(a+0.35,'up',0.4)} class="gold-t">someone at home.</div></h2>
  <p {A(a+0.9,'up',0.4)} class="lede" style="margin-top:44px;font-size:52px;line-height:64px">Students build things like this every week, and show them live.</p>
  <div {A(a+1.5,'fade',0.4)} style="margin-top:90px;display:flex;align-items:center;gap:26px">{mark(96,'white')}<div><div style="font-size:42px;font-weight:700">Teedians Community</div><div style="font-size:32px;font-weight:500;opacity:.85;margin-top:6px">Showcase Day · every Tuesday, 8 PM</div></div></div>
</section>''')
page(R, SC, "\n".join(body), css)
run(R, SC, "reel")
