import pathlib
REPO = pathlib.Path("/home/claude/teedians-founders-office--success-partnerships-")
KIT = REPO / "content-kit" / "carousels"
exec((KIT / "v4_head.py").read_text().replace("__file__", repr(str(KIT / "v4_head.py"))))
OUT = pathlib.Path("/home/claude/wrap7/out"); OUT.mkdir(exist_ok=True)
IMG = pathlib.Path("/home/claude/wrap7/img")
css += """
.card .row{font-size:19px;line-height:25px;padding:8px 0}.card .row b{min-width:150px}
.duo{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin-top:20px}
.duo figure{margin:0}
.duo .ph{height:236px;border-radius:18px;overflow:hidden;background:#ddd}
.duo .ph img{width:100%;height:100%;object-fit:cover;display:block}
.duo figcaption{font-size:16px;line-height:20px;margin-top:8px;color:var(--inkm);font-weight:600}
"""
s8 = slide(8, "Community · Off campus", f'''
<h1 style="font-size:56px;line-height:60px">Beyond the cohort.</h1>
<div class="duo">
<figure><div class="ph"><img src="file://{IMG}/hratn.jpg" style="object-position:66% 22%"></div><figcaption>HRATN Annual Conclave 2026</figcaption></figure>
<figure><div class="ph"><img src="file://{IMG}/proof_ama.jpg" style="object-position:50% 0%"></div><figcaption>Proof AMA No. 3 · Thu, Nov 26</figcaption></figure>
</div>
<div class="card" style="margin-top:16px;padding:12px 26px"><div class="row"><b>HR Conclave</b><span>GSthina went to the HRATN Annual Conclave, and came back with a lot to try.</span></div><div class="row"><b>HR Force</b><span>Open to 10 students. Talent Acquisition, fully remote, 1 hour a day.</span></div><div class="row"><b>Proof AMA</b><span>Boobesh AG cleared placements, got a tech offer, and chose marketing.</span></div><div class="row"><b>New colleges</b><span>In talks to take our framework to 2 more colleges.</span></div></div>''')
html = f"<!doctype html><meta charset=utf-8><style>{css}</style><body>{s8}</body>"
(OUT / "s8.html").write_text(html)
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": 720, "height": 900}, device_scale_factor=2)
    pg.goto("file://" + str(OUT / "s8.html")); pg.wait_for_timeout(1500)
    pg.query_selector("section.s").screenshot(path=str(OUT / "08c.jpg"), type="jpeg", quality=90)
    print("gap", pg.evaluate("""()=>{const s=document.querySelector('section.s');const f=s.querySelector('.foot').getBoundingClientRect();const k=[...s.children].filter(c=>!c.classList.contains('foot')&&!c.classList.contains('crop'));const l=k[k.length-1].getBoundingClientRect();return Math.round(f.top-l.bottom)}"""))
    print("imgs", pg.evaluate("[...document.images].map(i=>i.naturalWidth)"))
    b.close()
