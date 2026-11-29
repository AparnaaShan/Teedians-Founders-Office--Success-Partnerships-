"""Monthly wrap, November 2026. Run: python3 build.py"""
import pathlib
REPO = pathlib.Path("/home/claude/teedians-founders-office--success-partnerships-")
KIT = REPO / "content-kit" / "carousels"
exec((KIT / "v4_head.py").read_text().replace("__file__", repr(str(KIT / "v4_head.py"))))
IMG = pathlib.Path("/home/claude/monthly/img"); OUT = pathlib.Path("/home/claude/monthly/out"); OUT.mkdir(exist_ok=True)
P = lambda n: f"file://{IMG}/{n}"
css += """
.stats{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;margin-top:34px}
.stat{background:rgba(255,255,255,.10);border-radius:18px;padding:22px 20px}
.stat b{display:block;font-size:64px;line-height:64px;font-weight:800;letter-spacing:-.04em;color:#fff}
.stat span{display:block;margin-top:10px;font-size:19px;line-height:24px;color:rgba(255,255,255,.88);font-weight:500}
.lstats .stat{background:#fff}.lstats .stat b{color:var(--forest);font-size:58px;line-height:58px}.lstats .stat span{color:var(--ink)}
.faces{display:flex;gap:12px;margin-top:34px}
.faces img{width:76px;height:76px;border-radius:50%;object-fit:cover;box-shadow:0 0 0 3px rgba(255,255,255,.9)}
.card .row{font-size:19px;line-height:25px;padding:9px 0}.card .row b{min-width:150px}
.duo{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin-top:20px}
.duo figure{margin:0}.duo .ph{height:236px;border-radius:18px;overflow:hidden;background:#ddd}
.duo .ph img{width:100%;height:100%;object-fit:cover;display:block}
.duo figcaption{font-size:16px;line-height:20px;margin-top:8px;color:var(--muted);font-weight:600}
.trio{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;margin-top:30px}
.trio div{background:#fff;border-radius:18px;padding:20px 16px;text-align:center}
.trio img{width:120px;height:120px;border-radius:50%;object-fit:cover;display:block;margin:0 auto}
.trio b{display:block;margin-top:14px;font-size:22px;color:var(--forest);font-weight:700}
.trio span{display:block;margin-top:8px;font-size:17px;line-height:23px}
"""
S = []
faces = "".join(f'<img src="{P(n + ".png")}">' for n in ["navin", "niranjana", "selladurai", "rithik", "vidhya"])
S.append(slide(1, "Monthly wrap · November 2026", f'''
<h1 class="z" style="margin-top:44px;font-size:72px;line-height:74px">The month students took the mic.</h1>
<p class="lede z">Three cohorts started. Three new Teedians. And students hosted the sessions themselves.</p>
<div class="stats z">
<div class="stat"><b>54</b><span>applications</span></div>
<div class="stat"><b>3</b><span>cohorts started</span></div>
<div class="stat"><b>3</b><span>new Teedians</span></div>
</div>
<div class="faces z">{faces}</div>''', "forest"))

S.append(slide(2, "November in numbers", '''
<h1>Small things, every day, add up.</h1>
<div class="stats lstats">
<div class="stat"><b>46</b><span>joined the Hub</span></div>
<div class="stat"><b>97</b><span>daily cohort tasks done</span></div>
<div class="stat"><b>14</b><span>builds shown as proof of work</span></div>
<div class="stat"><b>6</b><span>portfolios made public</span></div>
<div class="stat"><b>4</b><span>Tea Kadai Talks</span></div>
<div class="stat"><b>4</b><span>Showcase Days</span></div>
</div>
<p class="cap">From the Teedians Hub, 1 to 30 November. Cohorts 5, 6 and 7 all started this month.</p>'''))

S.append(slide(3, "Students took the mic", '''
<h1>Students ran the room.</h1>
<p class="lede">No one waited to be asked.</p>
<div class="card"><div class="row"><b>Navin</b><span>Hosted Office Hours on procrastination, then a GD the students ran themselves.</span></div><div class="row"><b>Niranjana</b><span>Hosted her first Tea Kadai Talks, two days after she graduated.</span></div><div class="row"><b>Glory</b><span>Hosted Showcase Day and Project of the Month.</span></div><div class="row"><b>EPV</b><span>Vishnuvarthan and Sujay hosted English Pesalam Vaanga.</span></div><div class="row"><b>Madhan</b><span>Opened his mic first at our first live GD.</span></div></div>'''))

S.append(slide(4, "Builds of the month", f'''
<h1>Built between classes.</h1>
<div class="pic" style="height:150px;margin-top:20px"><img src="{P('carequeue.png')}" style="object-position:50% 30%"></div>
<div class="card" style="margin-top:18px;padding:16px 26px"><div class="row"><b>Tazim</b><span>A 3D map of a 300-acre campus, and a portfolio you open with your voice.</span></div><div class="row"><b>Selladurai</b><span>Sensai: a YouTube video in, a course out. Project of the Month.</span></div><div class="row"><b>Kumaran</b><span>LinkShield, a phishing-link checker, and an offline scam-call detector.</span></div><div class="row"><b>Rithik</b><span>CareQueue, a hospital queue app, on his first Tuesday. Then his first PCB.</span></div></div>
'''))

S.append(slide(5, "Lines we kept", f'''
<p class="big z" style="margin-top:44px;font-size:56px;line-height:60px">“Use AI to sharpen your thinking. Not to skip it.”</p>
<div class="av z" style="display:flex;gap:16px;align-items:center;margin-top:18px"><img src="{P('sairam.png')}" style="width:72px;height:72px;border-radius:50%;object-fit:cover"><p style="font-size:19px;line-height:26px"><b>Sairam Durairajan</b><br>Aerospace research scholar, IIT Madras</p></div>
<div class="card z" style="margin-top:24px"><div class="row"><b>GSthina</b><span>“Stop calling yourself a procrastinator. Make starting the easy part.”</span></div><div class="row"><b>Sujay</b><span>“Taking a risk is what you did, and the world gave that action a name.”</span></div></div>''', "gold"))

S.append(slide(6, "New Teedians", f'''
<h1>Three new Teedians.</h1>
<p class="lede">30 days, finished. Then they kept going.</p>
<div class="trio">
<div><img src="{P('niranjana.png')}"><b>Niranjana</b><span>Graduated on 16 Nov. Hosted Tea Kadai Talks two days later.</span></div>
<div><img src="{P('selladurai.png')}"><b>Selladurai</b><span>Graduated on 16 Nov. Sensai made Project of the Month.</span></div>
<div><img src="{P('navin.png')}"><b>Navin</b><span>Finished Cohort 4 at the top of the Hub Hall of Fame.</span></div>
</div>'''))

S.append(slide(7, "Tea Kadai Talks", '''
<h1>Questions we argued about.</h1>
<div class="card"><div class="steps"><div class="step"><i>1</i>Networking, told through real stories</div><div class="step"><i>2</i>Is a gap year worth it?</div><div class="step"><i>3</i>Why should anyone post online?</div><div class="step"><i>4</i>Prestige or pay, for your first job?</div><div class="step"><i>5</i>Is taking risks in college smart, or reckless?</div></div></div>
<p class="cap" style="font-size:20px">Every Wednesday, 8 PM. Bring your side.</p>'''))

S.append(slide(8, "Off campus", f'''
<h1 style="font-size:56px;line-height:60px">Beyond the cohort.</h1>
<div class="duo">
<figure><div class="ph"><img src="{P('hratn.jpg')}" style="object-position:66% 22%"></div><figcaption>HRATN Annual Conclave 2026</figcaption></figure>
<figure><div class="ph"><img src="{P('proof_ama.jpg')}" style="object-position:50% 0%"></div><figcaption>Proof AMA No. 3 · Thu, Nov 26</figcaption></figure>
</div>
<div class="card" style="margin-top:16px;padding:12px 26px"><div class="row"><b>HR Force</b><span>Open to 10 students. Talent Acquisition, fully remote, 1 hour a day.</span></div><div class="row"><b>Content Sprint</b><span>Started 22 Nov: one video a day, for 30 days.</span></div><div class="row"><b>New colleges</b><span>In talks to take our framework to 2 more colleges.</span></div></div>'''))

S.append(slide(9, "December", '''
<h1 class="z">Cohort 7 is live.</h1>
<p class="lede z" style="font-size:22px;line-height:31px">It started on 30 November. 30 days, 15 minutes a day, with a buddy who has your back. Want in on the next one?</p>
<div class="card z"><div class="row"><b>Mon–Fri, 7 PM</b><span>English Pesalam Vaanga</span></div><div class="row"><b>Tue, 8 PM</b><span>Showcase Day</span></div><div class="row"><b>Wed, 8 PM</b><span>Tea Kadai Talks</span></div></div>
<p class="z" style="margin-top:18px;font-size:19px;font-weight:600">Join at app.teedians.in/activities</p>''', "forest"))

names = ["Navin", "Niranjana", "Selladurai", "Glory", "Tazim", "Sujay", "Vishnuvarthan", "Kumaran", "Rithik", "Shifan",
         "Vidhya", "Madhan", "Priyanka", "Hanif", "Keerthana", "Musha", "Prithika", "Subha Shree", "Boobesh"]
chips = "".join(f'<span class="chip">{n}</span>' for n in names) + "".join(
    f'<span class="chip g">{n}</span>' for n in ["Sairam Durairajan", "Abinandhan", "Bharanivelan", "GSthina"])
S.append(slide(10, "Thank you", f'''
<h1>You made November.</h1>
<div class="card"><div class="chips">{chips}</div></div>
<p class="lede">And everyone who showed up, spoke up, or helped someone else.</p>'''))

html = f"<!doctype html><meta charset=utf-8><style>{css}</style><body>{''.join(S)}</body>"
(OUT / "monthly.html").write_text(html)
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": 720, "height": 900}, device_scale_factor=2)
    pg.goto("file://" + str(OUT / "monthly.html")); pg.wait_for_timeout(1500)
    pg.pdf(path=str(OUT / "Teedians_Monthly_Wrap_November_2026.pdf"), width="720px", height="900px", print_background=True)
    for i, el in enumerate(pg.query_selector_all("section.s"), 1):
        el.screenshot(path=str(OUT / f"{i:02d}.jpg"), type="jpeg", quality=90)
    print("gaps", pg.evaluate("""()=>[...document.querySelectorAll('section.s')].map(s=>{const f=s.querySelector('.foot').getBoundingClientRect();const k=[...s.children].filter(c=>!c.classList.contains('foot')&&!c.classList.contains('crop'));const l=k[k.length-1].getBoundingClientRect();return Math.round(f.top-l.bottom)})"""))
    print("broken imgs", pg.evaluate("[...document.images].filter(i=>!i.naturalWidth).map(i=>i.src)"))
    b.close()
