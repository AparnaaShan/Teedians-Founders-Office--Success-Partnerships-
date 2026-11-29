"""Carousel: Office Hours, hosted by Navin (11 and 25 Nov 2026)."""
import pathlib
REPO = pathlib.Path("/home/claude/teedians-founders-office--success-partnerships-")
KIT = REPO / "content-kit" / "carousels"
exec((KIT / "v4_head.py").read_text().replace("__file__", repr(str(KIT / "v4_head.py"))))
N = 6
IMG = "/home/claude/monthly/img"; OUT = pathlib.Path("/home/claude/navin_oh/out")
css += """
.card .row{font-size:20px;line-height:26px;padding:10px 0}.card .row b{min-width:130px}
.hero{width:220px;height:220px;border-radius:50%;object-fit:cover;box-shadow:0 0 0 5px rgba(255,255,255,.9);margin-top:34px}
"""
S = []
S.append(slide(1, "Office Hours · Hosted by Navin", f'''
<img class="hero z" src="file://{IMG}/navin.png">
<h1 class="z" style="margin-top:30px;font-size:66px;line-height:70px">Still in his cohort, he ran the room.</h1>
<p class="lede z">Navin hosted Office Hours twice in November. In between, he finished Cohort 4 at the top of the Hub Hall of Fame.</p>''', "forest"))
S.append(slide(2, "Office Hours · Wed, Nov 11", '''
<h1>Procrastination isn't laziness.</h1>
<p class="lede">Navin opened with it: <b style="color:var(--forest)">“It's an emotional regulation state.”</b> Then everyone shared their own version.</p>
<div class="card"><div class="row"><b>Tazim</b><span>TV and Instagram on autopilot.</span></div><div class="row"><b>Hanif</b><span>Quick 10-minute breaks that quietly eat the hour.</span></div><div class="row"><b>Sujay</b><span>The fear of picking the wrong project topic.</span></div><div class="row"><b>Selladurai</b><span>Assignments that sit at the back of your mind till the last night.</span></div></div>'''))
S.append(slide(3, "What the room took home", '''
<p class="big z" style="margin-top:46px;font-size:58px;line-height:62px">“You cannot overcome procrastination. You can only deal with it.”</p>
<p class="who z" style="color:var(--ink);font-size:19px">GSthina, mentor for the night</p>
<div class="card z"><div class="steps"><div class="step"><i>1</i>Notice one trigger that pulls you away.</div><div class="step"><i>2</i>Take the first small step right away.</div><div class="step"><i>3</i>Build one routine that makes starting easy.</div></div></div>''', "gold"))
S.append(slide(4, "Office Hours · Wed, Nov 25", '''
<h1>Two weeks later, the students ran it alone.</h1>
<p class="lede">No one from the team hosted. Navin opened an open GD for Sujay, Glory, Vidhya and Shifan.</p>
<div class="card"><div class="steps"><div class="step"><i>1</i>Prestige or pay: what should drive your career? No timer.</div><div class="step"><i>2</i>Is taking risks in college smart, or reckless? 90 seconds each.</div></div></div>
<p class="cap" style="font-size:20px">Where the room landed: a big name can't promise you safety.</p>'''))
S.append(slide(5, "In GSthina's words", f'''
<p class="big z" style="margin-top:60px;font-size:60px;line-height:64px">“Thank you, Navin, for bringing up the whole vibe.”</p>
<div class="z" style="display:flex;gap:18px;align-items:center;margin-top:34px"><img src="file://{IMG}/navin.png" style="width:96px;height:96px;border-radius:50%;object-fit:cover;box-shadow:0 0 0 3px rgba(255,255,255,.9)"><p style="font-size:21px;line-height:29px;color:rgba(255,255,255,.9)">He hosted while still finishing his own cohort. That's what we mean by students running the room.</p></div>''', "forest"))
S.append(slide(6, "Your turn", '''
<h1>Want to host one?</h1>
<p class="lede">Office Hours runs every Wednesday at 8 PM. This month, students run it.</p>
<div class="card"><div class="row"><b>Join</b><span>app.teedians.in/activities</span></div><div class="row"><b>Host</b><span>Comment "HOST" and we'll reach out.</span></div></div>
<p class="cap" style="font-size:20px">Thank you, Navin, Tazim, Hanif, Sujay, Selladurai, Glory, Vidhya and Shifan.</p>'''))
html = f"<!doctype html><meta charset=utf-8><style>{css}</style><body>{''.join(S)}</body>"
(OUT / "c.html").write_text(html)
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": 720, "height": 900}, device_scale_factor=2)
    pg.goto("file://" + str(OUT / "c.html")); pg.wait_for_timeout(1500)
    pg.pdf(path=str(OUT / "Teedians_Office_Hours_Navin.pdf"), width="720px", height="900px", print_background=True)
    for i, el in enumerate(pg.query_selector_all("section.s"), 1):
        el.screenshot(path=str(OUT / f"{i:02d}.jpg"), type="jpeg", quality=90)
    print("gaps", pg.evaluate("""()=>[...document.querySelectorAll('section.s')].map(s=>{const f=s.querySelector('.foot').getBoundingClientRect();const k=[...s.children].filter(c=>!c.classList.contains('foot')&&!c.classList.contains('crop'));const l=k[k.length-1].getBoundingClientRect();return Math.round(f.top-l.bottom)})"""))
    print("broken", pg.evaluate("[...document.images].filter(i=>!i.naturalWidth).length"))
    b.close()
