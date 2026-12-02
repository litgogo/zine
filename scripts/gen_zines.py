#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""14 期电子杂志 HTML 生成器 - zine-skill 档案风排版"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from episodes_data import EPISODES

OUT = os.path.expanduser('~/.hermes/workspace/zine-site/zines')
os.makedirs(OUT, exist_ok=True)

# 主题色轮换：牛皮纸/蓝图/油印机/森林墨水
THEMES = [
    ("t-a", "牛皮纸档案"),
    ("t-b", "蓝图档案"),
    ("t-c", "油印机风"),
    ("t-d", "森林墨水"),
]

def esc(s):
    return s.replace('&','&amp;').replace('<','&lt;').replace('>','&gt;')

def build(ep, theme_class, theme_name):
    slug = ep["slug"]
    date = ep["date"]; vol = ep["vol"]; show = ep["show"]; guest = ep["guest"]
    title = ep["title"]; core = ep["core"]
    points = ep["points"]; insight = ep.get("insight",""); quotes = ep["quotes"]
    connect = ep.get("connect",""); resonance = ep.get("resonance","")
    poster = ep["poster"]["line"]
    # 可选字段：非播客内容（现场演出等）可覆盖版式标签，默认与播客一致
    kicker = ep.get("kicker", "PODCAST ZINE")
    cast_label = ep.get("cast_label", "嘉宾")
    source_note = ep.get("source_note", "素材归档自 Gogo 的播客知识库（podcast-kb），本期由 Venues 排版。")
    source_short = ep.get("source_short", "podcast-kb 归档")
    resonance_html = "".join(f"<p>{esc(b)}</p>" for b in str(resonance).split("\n\n") if b.strip())
    # 导语：她指定要放在正文开头的文字，逐字照录，不改写
    lede_html = "".join(f'<p class="article-lede">{esc(p)}</p>'
                        for p in str(ep.get("lede","")).split("\n") if p.strip())
    cover_fit = ep.get("cover_fit", "cover")
    cover_min_h = ep.get("cover_min_h", "32vh")
    _coda = ep.get("coda")
    coda_html = ""
    if _coda:
        _cparas = "".join(f"<p>{esc(b)}</p>" for b in str(_coda["text"]).split("\n\n") if b.strip())
        coda_html = (f'\n    <div class="article-eyebrow">彩蛋 · Coda</div>\n'
                     f'    <h2 class="article-title">{esc(_coda["title"])}</h2>\n'
                     f'    {_cparas}\n')
    _feat = ep.get("feature")
    feature_html = ""
    if _feat:
        _paras = "".join(f"<p>{esc(b)}</p>" for b in str(_feat["text"]).split("\n\n") if b.strip())
        feature_html = (f'\n    <div class="article-eyebrow">附文 · 外部视角</div>\n'
                        f'    <h2 class="article-title">{esc(_feat["title"])}</h2>\n'
                        f'    <p><em>{esc(_feat.get("credit",""))}</em></p>\n'
                        f'    {_paras}\n    <p class="spacer"></p>')

    # 封面源：真实封面优先 (covers/<slug>.*)，没有则回退 HTML 海报 (posters/<slug>.png)
    import glob as _glob
    covers = _glob.glob(os.path.join(os.path.dirname(OUT), "covers", slug + ".*"))
    cover_src = (f"../covers/{os.path.basename(covers[0])}" if covers
                 else f"../posters/{slug}.png")

    # 章节
    sections = ""
    for i, (h, body) in enumerate(points, 1):
        sections += f"""
    <div class="article-eyebrow">Section 0{i}</div>
    <h2 class="article-title">{esc(h)}</h2>
    <p>{esc(body)}</p>
    <p class="spacer"></p>"""

    deep_html = ""
    if ep.get("deep_link"):
        _href = ep["deep_link"]
        for _pre in ("zines/", "../zines/", "./zines/"):
            if _href.startswith(_pre):
                _href = _href[len(_pre):]          # 页面本身就在 zines/ 下，用同级相对路径
        deep_html = ('<div class="wrap"><a class="deep-link" href="%s">%s</a></div>'
                     % (_href, esc(ep.get("deep_label", "这一期的深度阅读版"))))
    quotes_html = ""
    for q in quotes:
        quotes_html += f"""
    <blockquote>{esc(q)}</blockquote>"""

    html = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Zine · {esc(title)}</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Noto+Serif+SC:wght@300;400;600;700;900&family=Noto+Sans+SC:wght@300;400;500&family=Noto+Sans+Mono&family=Dancing+Script:wght@700&display=swap" rel="stylesheet">
<style>
*, *::before, *::after {{ box-sizing: border-box; margin: 0; padding: 0; }}
html {{ font-size: 16px; scroll-behavior: smooth; }}
:root, body.t-a {{
  --bg:#f5f0e8; --bg-warm:#ede8dc; --bg-rule:#d6ceb8; --ink:#2a2018; --ink-2:#4a3828;
  --ink-3:#8a7060; --accent:#8b2e1a; --accent-dim:rgba(139,46,26,.10); --rule:#c4b89a;
  --mono-bg:#e8e2d4; --tracing-bg:rgba(248,245,235,.55); --tracing-fold:#d8d0bc;
  --colophon-bg:#2a2018; --colophon-fg:rgba(245,240,232,.65); --colophon-acc:#d4916a;
}}
body.t-b {{
  --bg:#0d1b2a; --bg-warm:#112233; --bg-rule:#1e3a5f; --ink:#d4e5f7; --ink-2:#a8c8e8;
  --ink-3:#6898c0; --accent:#5bc0f8; --accent-dim:rgba(91,192,248,.12); --rule:#1e3a5f;
  --mono-bg:#0a1520; --tracing-bg:rgba(13,40,70,.55); --tracing-fold:#1a3050;
  --colophon-bg:#060e18; --colophon-fg:rgba(180,210,240,.65); --colophon-acc:#5bc0f8;
}}
body.t-c {{
  --bg:#fafaf5; --bg-warm:#f2f2ec; --bg-rule:#e0e0d8; --ink:#1a1a1a; --ink-2:#3a3a3a;
  --ink-3:#888888; --accent:#c0392b; --accent-dim:rgba(192,57,43,.08); --rule:#cccccc;
  --mono-bg:#f0f0ea; --tracing-bg:rgba(250,250,245,.6); --tracing-fold:#ddddd5;
  --colophon-bg:#1a1a1a; --colophon-fg:rgba(245,245,240,.65); --colophon-acc:#c0392b;
}}
body.t-d {{
  --bg:#f2f4ee; --bg-warm:#e8ece0; --bg-rule:#d0d8c4; --ink:#1e2818; --ink-2:#3a4830;
  --ink-3:#7a8a6a; --accent:#3a6e28; --accent-dim:rgba(58,110,40,.09); --rule:#c0caa8;
  --mono-bg:#e4ecd8; --tracing-bg:rgba(240,244,234,.55); --tracing-fold:#c8d4b4;
  --colophon-bg:#1e2818; --colophon-fg:rgba(232,236,224,.65); --colophon-acc:#7ab858;
}}
body {{
  background:var(--bg); color:var(--ink); font-family:'Noto Serif SC', Georgia, serif;
  line-height:1.85; -webkit-font-smoothing:antialiased;
}}
.zine-masthead {{
  position:sticky; top:0; z-index:100; background:var(--ink); color:var(--bg);
  display:flex; justify-content:space-between; align-items:center; padding:0 5vw; height:44px;
  font-family:'Noto Sans Mono', monospace; font-size:11px; letter-spacing:.16em; text-transform:uppercase;
}}
.masthead-name {{ flex:1; }} .masthead-issue {{ color:var(--accent); }}
.deep-link {{ display:inline-block; margin:0 0 3vh 0; font-family:'Noto Sans Mono',monospace; font-size:11px; letter-spacing:.08em; padding:4px 11px; text-decoration:none; border-radius:2px; color:#245a7d; border:1px solid rgba(36,90,125,.45); background:rgba(36,90,125,.07); transition:background .18s, border-color .18s; }}
.deep-link:hover {{ background:rgba(36,90,125,.14); border-color:rgba(36,90,125,.7); }}
.t-b .deep-link {{ color:#8fc4ea; border-color:rgba(143,196,234,.5); background:rgba(143,196,234,.10); }}
.t-b .deep-link:hover {{ background:rgba(143,196,234,.18); border-color:rgba(143,196,234,.75); }}
@media (max-width:640px) {{ .deep-link {{ display:block; text-align:center; font-size:11.5px; padding:10px 12px; margin:0 auto 3vh auto; max-width:100%; word-break:break-word; }} }}
.zine-cover {{
  max-width:960px; margin-inline:auto; padding:7vh 5vw 4vh; min-height:88vh;
  display:grid; grid-template-rows:auto auto auto 1fr auto; border-bottom:2px solid var(--ink);
}}
.cover-meta {{
  display:flex; align-items:center; gap:16px; font-family:'Noto Sans Mono',monospace;
  font-size:11px; letter-spacing:.2em; text-transform:uppercase; color:var(--ink-3); margin-bottom:4vh;
}}
.issue-rule {{ flex:1; height:1px; background:var(--rule); }}
.issue-theme {{ padding:3px 10px; border:1px solid var(--rule); color:var(--accent); }}
.cover-title {{
  font-family:'Noto Serif SC', serif; font-size:clamp(32px,5.2vw,64px); font-weight:900;
  line-height:1.12; letter-spacing:-.02em; color:var(--ink); margin-bottom:3vh;
}}
.cover-title em {{ font-style:italic; color:var(--accent); }}
.cover-sub {{
  font-family:'Noto Sans SC', sans-serif; font-size:clamp(13px,1.5vw,16px); font-weight:300;
  color:var(--ink-2); line-height:1.72; max-width:52ch; padding-left:18px;
  border-left:3px solid var(--accent); margin-bottom:4vh;
}}
.cover-image-slot {{
  background:var(--bg-warm); border:1px solid var(--rule); display:flex; align-items:center;
  justify-content:center; min-height:32vh; margin-bottom:3vh; overflow:hidden;
}}
.cover-image-slot img {{ width:100%; height:100%; object-fit:cover; filter:saturate(.8) contrast(1.02); }}
.cover-footer {{
  display:flex; justify-content:space-between; align-items:flex-end; font-family:'Noto Sans Mono',monospace;
  font-size:11px; letter-spacing:.14em; color:var(--ink-3); border-top:1px solid var(--rule);
  padding-top:2vh; text-transform:uppercase;
}}
.stamp {{ font-family:'Noto Serif SC',serif; font-size:28px; font-weight:900; letter-spacing:-.02em; color:var(--accent); opacity:.28; }}
.pull-quote-section {{ max-width:960px; margin-inline:auto; padding:6vh 5vw; border-bottom:1px solid var(--rule); }}
.tracing-card {{
  position:relative; padding:36px 44px 32px; background:var(--tracing-bg); backdrop-filter:blur(1px);
  border:1px solid rgba(128,120,100,.28); box-shadow:2px 4px 12px rgba(0,0,0,.07), 4px 8px 28px rgba(0,0,0,.05), inset 0 0 0 1px rgba(255,255,255,.5);
  background-image:linear-gradient(135deg, rgba(255,255,255,.65) 0%, rgba(240,235,218,.2) 100%);
}}
.tracing-card::after {{
  content:''; position:absolute; top:0; right:0; width:0; height:0; border-style:solid;
  border-width:0 24px 24px 0; border-color:transparent var(--tracing-fold) transparent transparent;
  filter:drop-shadow(-2px 2px 3px rgba(0,0,0,.10));
}}
.pq-small-text {{ font-family:'Noto Sans Mono',monospace; font-size:11px; line-height:1.8; color:var(--ink-2); max-width:52ch; margin:0 auto 24px; text-align:center; }}
.pq-script {{ font-family:'Dancing Script',cursive; font-size:clamp(28px,4vw,48px); font-weight:700; line-height:1.28; color:var(--ink); text-align:center; margin-bottom:20px; }}
.pq-cite {{ font-family:'Noto Sans Mono',monospace; font-size:10px; letter-spacing:.2em; color:var(--ink-3); text-align:center; text-transform:uppercase; display:block; }}
.pq-below {{ font-family:'Noto Sans Mono',monospace; font-size:11px; line-height:1.82; color:var(--ink-2); max-width:52ch; margin:20px auto 0; text-align:center; }}
.zine-body {{ max-width:960px; margin-inline:auto; padding:5vh 5vw; border-bottom:1px solid var(--rule); }}
.zine-body.two-col {{ display:grid; grid-template-columns:200px 1fr; gap:4.5vw; align-items:start; }}
.col-narrow {{ position:sticky; top:56px; }}
.sidebar-block {{ border-left:2px solid var(--rule); padding-left:14px; margin-bottom:2.8vh; }}
.sidebar-label {{ font-family:'Noto Sans Mono',monospace; font-size:9.5px; letter-spacing:.22em; text-transform:uppercase; color:var(--ink-3); margin-bottom:6px; }}
.sidebar-block p {{ font-family:'Noto Sans SC',sans-serif; font-size:12.5px; font-weight:300; color:var(--ink-2); line-height:1.72; }}
.sidebar-tag {{ display:inline-block; font-family:'Noto Sans Mono',monospace; font-size:9.5px; padding:2px 7px; margin:2px 2px 2px 0; border:1px solid var(--rule); color:var(--ink-3); letter-spacing:.1em; }}
.article-eyebrow {{ display:flex; align-items:center; gap:12px; font-family:'Noto Sans Mono',monospace; font-size:9.5px; letter-spacing:.22em; text-transform:uppercase; color:var(--ink-3); margin-bottom:10px; }}
.article-eyebrow::after {{ content:''; flex:1; height:1px; background:var(--rule); }}
.article-title {{ font-family:'Noto Serif SC',serif; font-size:clamp(21px,2.6vw,30px); font-weight:700; line-height:1.2; letter-spacing:-.015em; color:var(--ink); margin-bottom:2vh; padding-top:1.2vh; border-top:2px solid var(--accent); }}
.article-lede {{ font-family:'Noto Serif SC',serif; font-size:clamp(14px,1.5vw,16.5px); font-style:italic; font-weight:300; color:var(--ink-2); line-height:1.72; margin-bottom:2vh; }}
.col-wide p {{ font-family:'Noto Serif SC',serif; font-size:clamp(13.5px,1.3vw,15px); color:var(--ink-2); line-height:1.92; }}
.col-wide p.spacer {{ height:1.6vh; }}
.col-wide blockquote {{ margin:20px 0; padding:14px 20px; background:var(--bg-warm); border-left:3px solid var(--rule); font-family:'Noto Sans SC',sans-serif; font-size:13.5px; font-weight:300; color:var(--ink-2); line-height:1.82; }}
.tracing-appendix {{
  position:relative; max-width:900px; margin:52px auto 0; padding:32px 40px 28px; background:var(--tracing-bg);
  backdrop-filter:blur(2px); border:1px solid rgba(128,120,100,.3);
  box-shadow:1px 3px 8px rgba(0,0,0,.06), 3px 6px 20px rgba(0,0,0,.07), inset 0 0 0 1px rgba(255,255,255,.5);
  background-image:linear-gradient(135deg, rgba(255,255,255,.62) 0%, rgba(235,228,210,.22) 100%);
  transform:rotate(-.45deg); transform-origin:top left;
}}
.tracing-appendix::before {{
  content:'APPENDIX · 附页'; position:absolute; top:-11px; left:20px; font-family:'Noto Sans Mono',monospace;
  font-size:9px; letter-spacing:.24em; color:var(--ink-3); text-transform:uppercase; background:var(--bg); padding:0 8px;
}}
.appendix-inner {{ transform:rotate(.45deg); transform-origin:top left; }}
.appendix-title {{ font-family:'Dancing Script',cursive; font-size:28px; font-weight:700; color:var(--ink); margin-bottom:22px; letter-spacing:-.01em; }}
.appendix-grid {{ display:grid; grid-template-columns:1fr 1fr; gap:20px 36px; }}
.appendix-label {{ font-family:'Noto Sans Mono',monospace; font-size:9px; letter-spacing:.24em; text-transform:uppercase; color:var(--ink-3); margin-bottom:6px; padding-bottom:5px; border-bottom:1px dashed var(--rule); }}
.appendix-block p {{ font-family:'Noto Sans SC',sans-serif; font-size:12px; font-weight:300; color:var(--ink-2); line-height:1.78; }}
.appendix-rule {{ height:1px; background:rgba(128,120,100,.25); margin:20px 0 12px; }}
.appendix-fine {{ font-family:'Noto Sans Mono',monospace; font-size:9px; letter-spacing:.18em; color:var(--ink-3); text-transform:uppercase; opacity:.7; }}
.colophon {{ background:var(--colophon-bg); padding:6vh 5vw 7vh; margin-top:5vh; }}
.colophon-inner {{ max-width:960px; margin-inline:auto; }}
.colophon-grid {{ display:grid; grid-template-columns:1fr 1fr 1fr; gap:4vw; margin-bottom:4vh; }}
.colophon h5 {{ font-family:'Noto Sans Mono',monospace; font-size:9.5px; letter-spacing:.22em; text-transform:uppercase; color:var(--colophon-acc); margin-bottom:10px; }}
.colophon p {{ font-family:'Noto Sans SC',sans-serif; font-size:12.5px; font-weight:300; color:var(--colophon-fg); line-height:1.78; }}
.colophon-rule {{ height:1px; background:rgba(128,120,100,.2); margin-bottom:2.5vh; }}
.colophon-fine {{ font-family:'Noto Sans Mono',monospace; font-size:9.5px; letter-spacing:.18em; color:var(--colophon-fg); opacity:.35; text-transform:uppercase; }}
@media (max-width:640px) {{
  .zine-body.two-col {{ grid-template-columns:1fr; }}
  .col-narrow {{ position:static; }}
  .colophon-grid {{ grid-template-columns:1fr; gap:3vh; }}
  .appendix-grid {{ grid-template-columns:1fr; }}
  .tracing-appendix {{ margin:40px 0 0; }}
}}

.back-home {{ margin-left: 18px; font-size: 10px; letter-spacing: .1em; color: var(--accent); text-decoration: none; border-bottom: 1px solid currentColor; padding-bottom: 1px; }}
.back-home:hover {{ opacity: .7; }}
.back-home-footer {{ display: inline-block; margin: 0 0 14px; font-family: 'Noto Sans Mono', monospace; font-size: 10px; letter-spacing: .18em; text-transform: uppercase; color: var(--colophon-acc); text-decoration: none; border-bottom: 1px solid currentColor; padding-bottom: 2px; }}
.back-home-footer:hover {{ opacity: .7; }}
</style>
</head>
<body class="{theme_class}">

<header class="zine-masthead">
  <span class="masthead-name">{esc(show)}</span>
  <span class="masthead-issue">{vol} · {date}<a class="back-home" href="../index.html">← 返回首页</a></span>
</header>

<section class="zine-cover">
  <div class="cover-meta">
    <span>{esc(kicker)}</span>
    <span class="issue-rule"></span>
    <span class="issue-theme">{theme_name}</span>
  </div>
  <h1 class="cover-title">{'<br>'.join(esc(t) for t in str(title).split(chr(10)))}</h1>
  <p class="cover-sub">{esc(core)}</p>
  <div class="cover-image-slot" style="min-height:{cover_min_h}">
    <img src="{cover_src}" alt="{esc(title)} 封面" style="object-fit:{cover_fit}">
  </div>
  <div class="cover-footer">
    <span>{date} · {esc(guest)}</span>
    <span class="stamp">{vol}</span>
  </div>
</section>

{deep_html}

<section class="pull-quote-section">
  <div class="tracing-card">
    <p class="pq-small-text">{esc(show)} · {esc(poster)}</p>
    <div class="pq-script">{esc(quotes[0])}</div>
    <span class="pq-cite">—— 金句</span>
    <p class="pq-below">{esc(insight[:80]) if insight else ''}</p>
  </div>
</section>

<section class="zine-body two-col">
  <aside class="col-narrow">
    <div class="sidebar-block">
      <h4 class="sidebar-label">摘要</h4>
      <p>{esc(core[:60])}…</p>
    </div>
    <div class="sidebar-block">
      <h4 class="sidebar-label">{esc(cast_label)}</h4>
      <p>{esc(guest)}</p>
    </div>
    <div class="sidebar-block">
      <h4 class="sidebar-label">关联</h4>
      <p>{esc(connect[:80])}…</p>
    </div>
  </aside>
  <article class="col-wide">
    {lede_html}
    {sections}
    {quotes_html}
    <div class="article-eyebrow">Gogo 的思考</div>
    <h2 class="article-title">共振与提炼</h2>
    {resonance_html}
    <p class="spacer"></p>
    <p>{esc(insight)}</p>
    {coda_html}
    {feature_html}
  </article>
</section>

<div class="tracing-appendix">
  <div class="appendix-inner">
    <div class="appendix-title">附言 · Afterword</div>
    <div class="appendix-grid">
      <div class="appendix-block">
        <div class="appendix-label">总结</div>
        <p>{esc(core)}</p>
      </div>
      <div class="appendix-block">
        <div class="appendix-label">关联旧知</div>
        <p>{esc(connect)}</p>
      </div>
      <div class="appendix-block">
        <div class="appendix-label">我的思考</div>
        {resonance_html}
      </div>
      <div class="appendix-block">
        <div class="appendix-label">备注</div>
        <p>{esc(source_note)}</p>
      </div>
    </div>
    <div class="appendix-rule"></div>
    <div class="appendix-fine">本附页以硫酸纸印刷 · {vol} · {date}</div>
  </div>
</div>

<footer class="colophon">
  <div class="colophon-inner">
    <div class="colophon-grid">
      <div>
        <h5>关于本期</h5>
        <p>{esc(show)} · {esc(guest)}</p>
      </div>
      <div>
        <h5>出版信息</h5>
        <p>{date} · 由 Venues 制作<br>素材：{esc(source_short)}</p>
      </div>
      <div>
        <h5>设计信息</h5>
        <p>Noto Serif SC / Dancing Script<br>Zine Skill v2 · {theme_name}</p>
      </div>
    </div>
    <div class="colophon-rule"></div>
    <a class="back-home-footer" href="../index.html">← 返回档案首页</a>
    <p class="colophon-fine">© 2026 · {esc(kicker)} · {vol}</p>
  </div>
</footer>

</body>
</html>
"""
    path = os.path.join(OUT, f"{slug}.html")
    with open(path, "w", encoding="utf-8") as f:
        f.write(html)
    return path

if __name__ == "__main__":
    for i, ep in enumerate(EPISODES):
        # 备选风格 E · 康奈尔笔记：由 gen_cornell.py 独立生成，跳过轮换式档案风
        if ep.get("style") == "cornell":
            print(f"skip {ep['slug']} [康奈尔笔记风格 → gen_cornell.py]")
            continue
        if ep.get("theme"):
            theme_class, theme_name = ep["theme"], dict(THEMES)[ep["theme"]]
        else:
            theme_class, theme_name = THEMES[i % 4]
        p = build(ep, theme_class, theme_name)
        print(f"wrote {p} [{theme_name}]")
