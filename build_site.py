# -*- coding: utf-8 -*-
"""Generate index.html (support) and privacy.html from i18n.json."""
import json, os, html

BASE = os.path.dirname(os.path.abspath(__file__))
I18N = json.load(open(os.path.join(BASE, "i18n.json"), encoding="utf-8"))

LANG_LABELS = [
    ("zh", "中文"), ("zh-Hant", "繁體中文"), ("hi", "हिन्दी"), ("th", "ไทย"),
    ("ja", "日本語"), ("ko", "한국어"), ("ms", "Melayu"), ("id", "Indonesia"),
]

CSS = """
:root{--green:#155e46;--green-deep:#0f4433;--green-soft:#e8f3ee;--ink:#1c2321;--muted:#5d6b66;--line:#e2e8e5;--bg:#fbfcfb;--card:#fff}
*{box-sizing:border-box}html{-webkit-text-size-adjust:100%}
body{margin:0;background:var(--bg);color:var(--ink);font-family:-apple-system,BlinkMacSystemFont,"SF Pro Text","Helvetica Neue","PingFang SC","Hiragino Sans GB","Microsoft YaHei",sans-serif;font-size:16px;line-height:1.72}
a{color:var(--green);text-decoration:none}a:hover{text-decoration:underline}
header.site{background:linear-gradient(160deg,var(--green-deep),var(--green));color:#fff;padding:44px 20px 34px}
.wrap{max-width:820px;margin:0 auto;padding:0 20px}
.brand{display:flex;align-items:center;gap:14px}
.logo{width:52px;height:52px;border-radius:13px;flex:0 0 auto;background:#fff;display:flex;align-items:center;justify-content:center;font-weight:700;color:var(--green-deep);font-size:18px;box-shadow:0 4px 14px rgba(0,0,0,.18)}
h1{margin:0;font-size:26px;line-height:1.3}
.tagline{margin:4px 0 0;color:#cfe5da;font-size:15px}
nav.top{margin-top:22px;display:flex;flex-wrap:wrap;gap:8px}
nav.top a{color:#eaf5ef;border:1px solid rgba(255,255,255,.28);border-radius:999px;padding:6px 14px;font-size:14px;background:rgba(255,255,255,.06)}
nav.top a:hover{background:rgba(255,255,255,.14);text-decoration:none}
.langbar{margin-top:16px;display:flex;flex-wrap:wrap;gap:6px}
.langbar button{cursor:pointer;font:inherit;font-size:13px;color:#eaf5ef;background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.25);border-radius:999px;padding:5px 12px}
.langbar button.active{background:#fff;color:var(--green-deep);border-color:#fff;font-weight:600}
main{padding:36px 0 10px}section{margin:0 0 32px}
h2{font-size:19px;margin:0 0 12px;color:var(--green-deep)}
h3{font-size:16px;margin:22px 0 8px}p{margin:0 0 12px}ul{margin:0 0 14px;padding-left:22px}li{margin:5px 0}
.card{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:20px 22px;margin:0 0 14px}
.grid{display:grid;gap:14px;grid-template-columns:repeat(auto-fit,minmax(230px,1fr))}.grid .card{margin:0}
details{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:14px 18px;margin-bottom:10px}
details summary{cursor:pointer;font-weight:600;list-style:none}details summary::-webkit-details-marker{display:none}
details summary::before{content:"＋";color:var(--green);font-weight:700;margin-right:8px}details[open] summary::before{content:"－"}
details p{margin:10px 0 2px;color:#33413c;font-size:15px}
.note{border-left:3px solid var(--green);background:var(--green-soft);padding:12px 16px;border-radius:0 10px 10px 0;font-size:15px;color:#24463a}
.muted{color:var(--muted);font-size:14px}
footer{border-top:1px solid var(--line);margin-top:30px;padding:26px 0 44px;color:var(--muted);font-size:13.5px}
footer .links{display:flex;flex-wrap:wrap;gap:6px 18px;margin-bottom:10px}
@media(max-width:520px){header.site{padding:34px 0 28px}h1{font-size:22px}main{padding-top:26px}.card{padding:16px}}
"""

JS = """
const I18N = __I18N__;
const LANGS = __LANGS__;
function detectLang(){
  const p=(navigator.language||"zh").toLowerCase();
  if(/zh-tw|zh-hk|zh-mo/.test(p)) return "zh-Hant";
  if(p.startsWith("zh")) return "zh";
  for(const [c] of LANGS){ if(p.startsWith(c)) return c; }
  return "zh";
}
function applyLang(l){
  if(!I18N[l]) l="zh";
  localStorage.setItem("vms-lang",l);
  document.documentElement.lang=l;
  document.querySelectorAll("[data-i18n]").forEach(function(e){
    const k=e.dataset.i18n;
    e.textContent=(I18N[l]&&I18N[l][k])||I18N.zh[k]||"";
  });
  document.querySelectorAll(".langbar button").forEach(function(b){
    b.classList.toggle("active", b.dataset.lang===l);
  });
}
function init(){
  const saved=localStorage.getItem("vms-lang");
  applyLang(saved||detectLang());
}
document.addEventListener("DOMContentLoaded",init);
"""

LANG_BTNS = "\n".join(
    f'<button type="button" data-lang="{c}" onclick="applyLang(\'{c}\')">{html.escape(label)}</button>'
    for c, label in LANG_LABELS
)


def page(title_key, body, nav_active):
    return f"""<!doctype html>
<html lang="zh">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title data-i18n="{title_key}"></title>
<meta name="description" content="英语单词修仙传 · 技术支持与隐私政策">
<style>{CSS}</style>
</head>
<body>
<header class="site">
  <div class="wrap">
    <div class="brand">
      <div class="logo">修</div>
      <div>
        <h1 data-i18n="support.brand_title"></h1>
        <p class="tagline" data-i18n="support.tagline"></p>
      </div>
    </div>
    <nav class="top">
      <a href="index.html"{' class="active"' if nav_active=='support' else ''} data-i18n="support.nav_support"></a>
      <a href="privacy.html"{' class="active"' if nav_active=='privacy' else ''} data-i18n="support.nav_privacy"></a>
    </nav>
    <div class="langbar" id="langbar">{LANG_BTNS}</div>
  </div>
</header>
<main class="wrap">
{body}
</main>
<footer>
  <div class="wrap">
    <div class="links">
      <a href="index.html" data-i18n="support.nav_support"></a>
      <a href="privacy.html" data-i18n="support.nav_privacy"></a>
      <a href="mailto:thoexxr@hotmail.com">thoexxr@hotmail.com</a>
    </div>
    <p><span data-i18n="support.footer_rights"></span><br>
    <span data-i18n="support.footer_updated"></span></p>
  </div>
</footer>
<script>{JS}</script>
</body>
</html>"""


def support_body():
    what_items = "".join(f"<li data-i18n='support.what_{i}'></li>" for i in range(1, 6))
    how_cards = "".join(
        f'<div class="card"><h3 data-i18n="support.how_{i}_t"></h3><p class="muted" data-i18n="support.how_{i}_d"></p></div>'
        for i in range(1, 5)
    )
    faqs = "".join(
        f"""<details>
<summary data-i18n="support.faq_{i}_q"></summary>
<p data-i18n="support.faq_{i}_a"></p>
</details>"""
        for i in range(1, 6)
    )
    return f"""
  <section>
    <h2 data-i18n="support.contact_title"></h2>
    <div class="card">
      <p><strong data-i18n="support.contact_email_label"></strong>
         <a href="mailto:thoexxr@hotmail.com">thoexxr@hotmail.com</a></p>
      <p class="muted" data-i18n="support.contact_note"></p>
      <p class="muted" data-i18n="support.contact_alt"></p>
    </div>
  </section>
  <section>
    <h2 data-i18n="support.what_title"></h2>
    <div class="card"><ul>{what_items}</ul></div>
  </section>
  <section>
    <h2 data-i18n="support.how_title"></h2>
    <div class="grid">{how_cards}</div>
  </section>
  <section>
    <h2 data-i18n="support.faq_title"></h2>
    {faqs}
  </section>
"""


def privacy_body():
    ps = "".join(
        f"""<div class="card">
<h3 data-i18n="privacy.p{i}_title"></h3>
<p data-i18n="privacy.p{i}_body"></p>
</div>"""
        for i in range(1, 10)
    )
    return f"""
  <section>
    <div class="note" data-i18n="privacy.one_line"></div>
  </section>
  <section>
    <h2 data-i18n="privacy.privacy_title"></h2>
    {ps}
  </section>
"""


def main():
    js_i18n = json.dumps(I18N, ensure_ascii=False)
    js_langs = json.dumps(LANG_LABELS, ensure_ascii=False)
    global JS
    JS = JS.replace("__I18N__", js_i18n).replace("__LANGS__", js_langs)

    index = page("support.brand_title", support_body(), "support")
    privacy = page("privacy.privacy_title", privacy_body(), "privacy")

    open(os.path.join(BASE, "index.html"), "w", encoding="utf-8").write(index)
    open(os.path.join(BASE, "privacy.html"), "w", encoding="utf-8").write(privacy)
    print("generated index.html, privacy.html")


if __name__ == "__main__":
    main()
