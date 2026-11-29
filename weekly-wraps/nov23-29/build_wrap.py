"""Weekly wrap, Nov 23-29 2026. Run: python3 build_wrap.py <img_dir> <out_dir>"""
import pathlib, sys
KIT = pathlib.Path(__file__).resolve().parents[2] / "content-kit" / "carousels"
exec((KIT / "v4_head.py").read_text().replace("__file__", repr(str(KIT / "v4_head.py"))))

IMG = pathlib.Path(sys.argv[1]); OUT = pathlib.Path(sys.argv[2]); OUT.mkdir(parents=True, exist_ok=True)
P = lambda n: f"file://{IMG}/{n}.png"

css += """
.stats{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;margin-top:34px}
.stat{background:rgba(255,255,255,.10);border-radius:18px;padding:22px 20px}
.stat b{display:block;font-size:64px;line-height:64px;font-weight:800;letter-spacing:-.04em;color:#fff}
.stat span{display:block;margin-top:10px;font-size:19px;line-height:24px;color:rgba(255,255,255,.88);font-weight:500}
.faces{display:flex;gap:12px;margin-top:34px}
.faces img{width:76px;height:76px;border-radius:50%;object-fit:cover;box-shadow:0 0 0 3px rgba(255,255,255,.9)}
.sc .row{font-size:20px;line-height:26px;padding:10px 0}.sc .row b{min-width:110px}
.card .row b{min-width:172px}
.vs{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin-top:26px}
.vs div{background:#fff;border-radius:18px;padding:20px 22px}
.vs b{display:block;font-size:30px;line-height:34px;font-weight:800;color:var(--forest);letter-spacing:-.02em}
.vs span{display:block;margin-top:8px;font-size:19px;line-height:26px}
.av{display:flex;gap:16px;align-items:center;margin-top:22px}
.av img{width:96px;height:96px;border-radius:50%;object-fit:cover;flex:none}
.av p{font-size:20px;line-height:28px}.av p b{color:var(--forest)}
"""

S = []
faces = "".join(f'<img src="{P(n)}">' for n in ["selladurai", "navin", "vidhya", "rithik"])
S.append(slide(1, "Weekly wrap · Nov 23–29", f'''
<h1 class="z" style="margin-top:44px;font-size:74px;line-height:76px">Builders on stage. Students in charge.</h1>
<p class="lede z">Three projects of the month. A GD the students ran themselves. And new portfolios going live.</p>
<div class="stats z">
<div class="stat"><b>3</b><span>projects of the month</span></div>
<div class="stat"><b>2</b><span>GD rounds, student-run</span></div>
<div class="stat"><b>3</b><span>new portfolios</span></div>
</div>
<div class="faces z">{faces}</div>''', "forest"))

S.append(slide(2, "Project of the Month · Tue, Nov 24", f'''
<h1 style="font-size:58px;line-height:62px">Three builds made it to the stage.</h1>
<p class="lede" style="margin-top:12px;font-size:22px;line-height:31px">Glory hosted the showcase. Seniors Abinandhan and Bharanivelan joined to listen and share feedback.</p>
<div class="pic" style="height:186px;margin-top:18px"><img src="{P('map')}" style="object-position:50% 40%"></div>
<div class="card sc" style="margin-top:18px;padding:16px 26px"><div class="row"><b>Tazim</b><span>An interactive 3D map of a college campus.</span></div><div class="row"><b>Selladurai</b><span>Sensai: turns a YouTube video into a structured course.</span></div><div class="row"><b>Shifan</b><span>Downloads all your Google Classroom files at once.</span></div></div>'''))

S.append(slide(3, "Project of the Month · Sensai", f'''
<h1 style="font-size:56px;line-height:60px">A YouTube video in. A course out.</h1>
<div class="av"><img src="{P('selladurai')}"><p><b>Selladurai</b> built Sensai with React and Supabase. Paste a video link and get the key concepts, notes and a skill map.</p></div>
<div class="pic" style="height:250px;margin-top:24px"><img src="{P('sensai')}" style="object-position:50% 30%"></div>
<div class="card" style="background:var(--gold-soft);margin-top:20px"><p style="font-size:21px;line-height:30px"><b style="color:var(--gold-text)">The seniors' push:</b> think about it as a product, not just a project.</p></div>'''))

S.append(slide(4, "Tea Kadai Talks · Wed, Nov 25", f'''
<h1>This time, the students ran the room.</h1>
<p class="lede">An open GD, two rounds. Navin hosted. Sujay, Glory, Vidhya and Shifan took the floor.</p>
<div class="card"><div class="steps"><div class="step"><i>1</i>Prestige or pay: what should drive your career choice? No timer.</div><div class="step"><i>2</i>Is taking risks in college smart or reckless? 90 seconds each.</div></div></div>
<p class="cap" style="font-size:20px">Open it, build on a point, or sum it up. Those score the most in a real GD.</p>'''))

S.append(slide(5, "What the room landed on", '''
<p class="big z" style="margin-top:46px;font-size:64px;line-height:68px">A big brand can't promise you safety.</p>
<p class="lede z" style="margin-top:20px">Brands bring growth and a network. Startup pay meets needs today. The room agreed: a company's policies matter more than its name.</p>
<div class="card z" style="margin-top:26px"><p style="font-size:22px;line-height:31px"><b style="color:var(--forest)">On risk:</b> college is the cheapest place to explore. Take calculated risks that fit your goals, and don't drop your core subjects.</p></div>''', "gold"))

S.append(slide(6, "Builder of the week", '''
<h1>A scam-call detector that runs offline.</h1>
<p class="lede">Kumaran took on the detection module for his team's project, NEUROSENTRIX.</p>
<div class="card"><div class="row"><b>What it does</b><span>Scans call transcripts for urgency, fake authority and "digital arrest" words, then gives a risk score.</span></div><div class="row"><b>Why offline</b><span>It runs on the device. No cloud, so the call stays private.</span></div><div class="row"><b>The lesson</b><span>Everyday urgency, like a delivery reminder, set it off. Looking for urgency plus threat fixed it.</span></div></div>'''))

S.append(slide(7, "Cohort 6 · Learning out loud", f'''
<h1>From YouTube to his first PCB.</h1>
<div class="av"><img src="{P('rithik')}"><p><b>Rithik</b>, in his second week of Cohort 6, learned to design a one-layer PCB in Altium. Sujay, a senior here, showed him how to learn it.</p></div>
<div class="card" style="background:var(--gold-soft)"><p style="font-size:23px;line-height:33px;font-weight:600;color:var(--gold-text)">“A bold attempt is half success.”</p><p class="who" style="margin-top:6px">Rithik</p></div>
<p class="cap" style="font-size:20px">Up next for him: thermal spacing and multi-layer boards.</p>'''))

S.append(slide(8, "Community · Growing", '''
<h1 style="font-size:60px;line-height:64px">Teedians, beyond the cohort.</h1>
<div class="card" style="margin-top:22px"><div class="row"><b>HR Conclave</b><span>GSthina went to the HRATN Annual Conclave. He came back with a lot to try out.</span></div><div class="row"><b>New colleges</b><span>We're in talks to take our framework to 2 more colleges.</span></div><div class="row"><b>HR Force</b><span>Open to 10 students: hands-on Talent Acquisition and how organisations run. Remote, 1 hour a day.</span></div><div class="row"><b>Portfolios</b><span>Keerthana, Glory and Navin made theirs public on the Hub.</span></div></div>
<p class="cap" style="font-size:19px;line-height:26px">Thank you, Abinandhan, Annapoorani, Gopika, Harini, Niranjan and Sruthi, for building HR Force before us.</p>'''))

S.append(slide(9, "Next week", '''
<h1 class="z">Cohort 7 starts Monday.</h1>
<p class="lede z" style="font-size:22px;line-height:31px">30 days, 15 minutes a day, with a buddy who has your back. Missed it? The next one opens on Dec 7.</p>
<div class="card z"><div class="row"><b>Mon, Nov 30</b><span>Cohort 7 begins</span></div><div class="row"><b>Mon–Fri, 7 PM</b><span>English Pesalam Vaanga</span></div><div class="row"><b>Tue, 8 PM</b><span>Showcase Day</span></div><div class="row"><b>Wed, 8 PM</b><span>Tea Kadai Talks</span></div></div>
<p class="z" style="margin-top:18px;font-size:19px;font-weight:600">Join at app.teedians.in/activities</p>''', "forest"))

names = ["Glory", "Tazim", "Selladurai", "Shifan", "Navin", "Sujay", "Vidhya", "Kumaran", "Rithik", "Keerthana",
         "Naveen"]
chips = "".join(f'<span class="chip">{n}</span>' for n in names) + \
    '<span class="chip g">Abinandhan</span><span class="chip g">Bharanivelan</span><span class="chip g">GSthina</span>'
S.append(slide(10, "Thank you", f'''
<h1>You made the week.</h1>
<div class="card"><div class="chips">{chips}</div></div>
<p class="lede">Thank you to everyone who built, spoke up, or helped someone else.</p>'''))

html = f"<!doctype html><meta charset=utf-8><style>{css}</style><body>{''.join(S)}</body>"
(OUT / "wrap.html").write_text(html)
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": 720, "height": 900}, device_scale_factor=2)
    pg.goto("file://" + str(OUT / "wrap.html")); pg.wait_for_timeout(1200)
    pg.pdf(path=str(OUT / "Teedians_Weekly_Wrap_Nov23-29.pdf"), width="720px", height="900px", print_background=True)
    for i, el in enumerate(pg.query_selector_all("section.s"), 1):
        el.screenshot(path=str(OUT / f"{i:02d}.jpg"), type="jpeg", quality=90)
    print("gaps", pg.evaluate("""()=>[...document.querySelectorAll('section.s')].map(s=>{const f=s.querySelector('.foot').getBoundingClientRect();const k=[...s.children].filter(c=>!c.classList.contains('foot')&&!c.classList.contains('crop'));const l=k[k.length-1].getBoundingClientRect();return Math.round(f.top-l.bottom)})"""))
    print("font", pg.evaluate("document.fonts.check('700 64px \"Bricolage Grotesque\"')"))
    b.close()
