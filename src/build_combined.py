import re, html, os
import zoom_assets

_HERE = os.path.dirname(os.path.abspath(__file__))
_TMP = os.path.join(_HERE, "..", "build-tmp")
NV_SRC = os.path.join(_TMP, "poradnik-reaper-osara-nvda-podcast.html")
LV_SRC = os.path.join(_TMP, "poradnik-reaper-slabowidzacy.html")
OUT = os.path.join(_HERE, "..", "deploy", "site", "index.html")

EVENT = "Nagrywaj ShareOko"
MAIL = "kontakt@vestmedia.pl"
SITE = "https://vestmedia.pl"

def extract_style(src_html):
    m = re.search(r"<style>(.*?)</style>", src_html, re.S)
    return m.group(1)

def extract_body(src_html):
    m = re.search(r"<body>(.*?)</body>", src_html, re.S)
    body = m.group(1)
    # strip the skip-links div (we provide one shared skip link in the outer shell)
    body = re.sub(r'<div class="skip">.*?</div>\s*', '', body, count=1, flags=re.S)
    return body

def prefix_ids(s, prefix):
    s = re.sub(r'id="([a-zA-Z0-9_-]+)"', lambda m: f'id="{prefix}-{m.group(1)}"', s)
    s = re.sub(r'href="#([a-zA-Z0-9_-]+)"', lambda m: f'href="#{prefix}-{m.group(1)}"', s)
    s = re.sub(r'aria-labelledby="([a-zA-Z0-9_-]+)"', lambda m: f'aria-labelledby="{prefix}-{m.group(1)}"', s)
    s = re.sub(r'aria-label="Nawigacja po rozdziale: ', 'aria-label="Nawigacja po rozdziale: ', s)
    return s

nv_html = open(NV_SRC, encoding="utf-8").read()
lv_html = open(LV_SRC, encoding="utf-8").read()

nv_body = prefix_ids(extract_body(nv_html), "nv")
lv_body = prefix_ids(extract_body(lv_html), "lv")

nv_panel = f'<div id="panel-nv" class="guide-panel" role="region" aria-label="Poradnik dla niewidomych" hidden>{nv_body}</div>'
lv_panel = f'<div id="panel-lv" class="guide-panel" role="region" aria-label="Poradnik dla słabowidzących" hidden>{lv_body}</div>'

CSS = """
:root { --bg:#ffffff; --fg:#111111; --muted:#3a3a3a; --link:#0b3d91; --accent:#0b3d91; --border:#767676; --codebg:#eef1f6; --focus:#b45f00; --imgborder:#c0392b; --btnfg:#ffffff; }
@media (prefers-color-scheme: dark) { :root { --bg:#121212; --fg:#f6f6f6; --muted:#d8d8d8; --link:#9ec5ff; --accent:#9ec5ff; --border:#8a8a8a; --codebg:#222a36; --focus:#ffb454; --imgborder:#ff6b5b; --btnfg:#0b1320; } }
:root[data-theme="light"] { --bg:#ffffff; --fg:#111111; --muted:#3a3a3a; --link:#0b3d91; --accent:#0b3d91; --border:#767676; --codebg:#eef1f6; --focus:#b45f00; --imgborder:#c0392b; --btnfg:#ffffff; }
:root[data-theme="dark"] { --bg:#121212; --fg:#f6f6f6; --muted:#d8d8d8; --link:#9ec5ff; --accent:#9ec5ff; --border:#8a8a8a; --codebg:#222a36; --focus:#ffb454; --imgborder:#ff6b5b; --btnfg:#0b1320; }
html { scroll-behavior:smooth; }
@media (prefers-reduced-motion: reduce) { html { scroll-behavior:auto; } }
body { margin:0; background:var(--bg); color:var(--fg); font:1.2rem/1.65 system-ui, "Segoe UI", Arial, sans-serif; }
.wrap { max-width:52rem; margin:0 auto; padding:0 1.25rem 3rem; }
a { color:var(--link); text-underline-offset:0.15em; }
a:hover { text-decoration-thickness:0.18em; }
:focus-visible { outline:4px solid var(--focus); outline-offset:3px; }
.skip a { position:absolute; left:-999rem; top:0; background:var(--bg); color:var(--fg); padding:0.85rem 1.1rem; border:3px solid var(--accent); z-index:20; font-size:1.1rem; }
.skip a:focus { left:0.5rem; top:0.5rem; }

/* top bar (shared, always visible) */
.top-bar { border-bottom:4px solid var(--accent); background:var(--bg); }
.top-bar-inner { max-width:52rem; margin:0 auto; padding:1.25rem 1.25rem 1rem; }
.top-bar h1 { font-size:1.7rem; line-height:1.25; margin:0 0 0.3rem; }
.top-bar .tagline { margin:0 0 1rem; color:var(--muted); font-size:1.05rem; }
.a11y-bar { display:flex; flex-wrap:wrap; align-items:center; gap:0.6rem; margin-bottom:1rem; }
.a11y-bar button { font:inherit; font-size:1rem; padding:0.5rem 0.9rem; border:2px solid var(--accent); border-radius:0.4rem; background:var(--bg); color:var(--fg); cursor:pointer; }
.a11y-bar button[aria-pressed="true"] { background:var(--accent); color:var(--btnfg); }
.a11y-label { font-size:1rem; color:var(--muted); }
.version-switch { display:flex; gap:0; border:2px solid var(--accent); border-radius:0.5rem; overflow:hidden; }
.version-btn { flex:1 1 50%; font:inherit; font-size:1.15rem; font-weight:700; padding:0.9rem 0.75rem; border:0; background:var(--bg); color:var(--fg); cursor:pointer; text-align:center; border-right:2px solid var(--accent); }
.version-btn:last-child { border-right:0; }
.version-btn[aria-pressed="true"] { background:var(--accent); color:var(--btnfg); }

/* choose screen */
#panel-choose .wrap { padding-top:1.5rem; }
.notice { border:2px solid var(--accent); border-radius:0.5rem; padding:0.9rem 1.1rem; margin:1rem 0; }
.choices { display:flex; flex-direction:column; gap:1.25rem; margin:2rem 0; }
.choice-btn { display:block; width:100%; text-align:left; border:3px solid var(--accent); border-radius:0.75rem; padding:1.5rem 1.6rem; background:var(--codebg); color:var(--fg); font:inherit; cursor:pointer; }
.choice-btn:hover, .choice-btn:focus-visible { background:var(--accent); color:var(--btnfg); }
.choice-btn .eyebrow { display:block; font-size:1rem; font-weight:600; text-transform:uppercase; letter-spacing:0.04em; color:var(--muted); margin-bottom:0.35rem; }
.choice-btn:hover .eyebrow, .choice-btn:focus-visible .eyebrow { color:inherit; }
.choice-btn .title { display:block; font-size:1.6rem; font-weight:700; margin-bottom:0.4rem; }
.choice-btn .desc { display:block; font-size:1.05rem; }

/* guide panels */
.guide-panel[hidden] { display:none; }
#panel-nv { font-size:1.125rem; line-height:1.65; }
#panel-lv { font-size:1.25rem; line-height:1.7; }
#panel-nv .wrap { max-width:48rem; }
#panel-lv .wrap { max-width:52rem; }
header.site-header { border-bottom:3px solid var(--accent); padding:1.5rem 0 1rem; margin-bottom:1.5rem; }
header.site-header h1 { font-size:1.9rem; line-height:1.25; margin:0 0 0.5rem; }
h2 { font-size:1.6rem; line-height:1.3; margin:2.5rem 0 1rem; padding-top:1rem; border-top:2px solid var(--border); scroll-margin-top:1rem; }
h3 { font-size:1.3rem; line-height:1.35; margin:2rem 0 0.75rem; scroll-margin-top:1rem; }
p, li { max-width:44rem; }
li { margin:0.4rem 0; }
kbd, code { font-family:Consolas, "Courier New", monospace; font-size:0.95em; background:var(--codebg); border:1px solid var(--border); border-radius:0.25rem; padding:0.05em 0.35em; }
table { border-collapse:collapse; width:100%; margin:1rem 0; font-size:1rem; }
caption { text-align:left; font-weight:bold; padding:0.5rem 0; }
th, td { border:1px solid var(--border); padding:0.5rem 0.6rem; text-align:left; vertical-align:top; }
th { background:var(--codebg); }
.table-wrap { overflow-x:auto; }
.toc, .toc ul { padding-left:1.4rem; }
.toc > li { margin:0.6rem 0; font-weight:600; }
.toc ul li { font-weight:400; margin:0.25rem 0; }
.chapnav { margin-top:2rem; padding-top:1rem; border-top:1px dashed var(--border); }
.chapnav ul { list-style:none; padding:0; margin:0; }
.chapnav li { margin:0.5rem 0; }
footer { border-top:3px solid var(--accent); margin-top:3rem; padding-top:1rem; font-size:1rem; color:var(--muted); }
figure { margin:1.1rem 0 1.6rem; }
img.fig { display:block; max-width:100%; height:auto; border:3px solid var(--imgborder); border-radius:0.4rem; box-shadow:0 2px 10px rgba(0,0,0,0.18); }
@media (max-width: 30rem) {
  .version-btn { font-size:1rem; padding:0.8rem 0.5rem; }
  .a11y-bar { font-size:0.95rem; }
}
@media print { .skip, .chapnav, .top-bar { display:none; } a { color:inherit; } }
""" + zoom_assets.CSS_SNIPPET

SCRIPT = zoom_assets.JS_SNIPPET + """
(function(){
  function safeGet(k){ try{ return localStorage.getItem(k); } catch(e){ return null; } }
  function safeSet(k,v){ try{ localStorage.setItem(k,v); } catch(e){} }
  var root = document.documentElement;
  var savedTheme = safeGet('rvm_theme');
  if (savedTheme) root.setAttribute('data-theme', savedTheme);
  var savedFsize = safeGet('rvm_fsize');
  if (savedFsize) root.style.fontSize = savedFsize + '%';

  function showPanel(which){
    var panels = { choose: document.getElementById('panel-choose'), nv: document.getElementById('panel-nv'), lv: document.getElementById('panel-lv') };
    Object.keys(panels).forEach(function(k){
      if (!panels[k]) return;
      if (k === which) panels[k].removeAttribute('hidden');
      else panels[k].setAttribute('hidden', '');
    });
    document.querySelectorAll('.version-btn').forEach(function(b){
      b.setAttribute('aria-pressed', b.getAttribute('data-panel') === which ? 'true' : 'false');
    });
    if (which !== 'choose') {
      location.hash = which;
      var target = panels[which];
      if (target) target.focus({preventScroll:false});
      if (window.rvmInitZoomFigs) window.rvmInitZoomFigs(target);
      window.scrollTo(0,0);
    } else if (location.hash) {
      history.replaceState(null, '', location.pathname);
    }
  }

  document.addEventListener('DOMContentLoaded', function(){
    document.querySelectorAll('[data-panel]').forEach(function(el){
      el.addEventListener('click', function(ev){
        ev.preventDefault();
        showPanel(el.getAttribute('data-panel'));
      });
    });

    var startHash = (location.hash || '').replace('#','');
    if (startHash === 'nv' || startHash === 'lv') showPanel(startHash);
    else showPanel('choose');

    var themeBtn = document.getElementById('theme-toggle');
    function syncTheme(){
      var cur = root.getAttribute('data-theme');
      var isDark = cur === 'dark' || (!cur && window.matchMedia('(prefers-color-scheme: dark)').matches);
      themeBtn.setAttribute('aria-pressed', isDark ? 'true' : 'false');
      themeBtn.textContent = isDark ? '\\u2600\\ufe0f Tryb jasny' : '\\ud83c\\udf19 Tryb ciemny';
    }
    syncTheme();
    themeBtn.addEventListener('click', function(){
      var cur = root.getAttribute('data-theme');
      var isDark = cur === 'dark' || (!cur && window.matchMedia('(prefers-color-scheme: dark)').matches);
      var next = isDark ? 'light' : 'dark';
      root.setAttribute('data-theme', next);
      safeSet('rvm_theme', next);
      syncTheme();
    });

    var fbtns = document.querySelectorAll('[data-fsize]');
    function syncFsize(){
      var cur = root.style.fontSize || '100%';
      fbtns.forEach(function(b){
        b.setAttribute('aria-pressed', (b.getAttribute('data-fsize') + '%' === cur) ? 'true' : 'false');
      });
    }
    syncFsize();
    fbtns.forEach(function(b){
      b.addEventListener('click', function(){
        var v = b.getAttribute('data-fsize') + '%';
        root.style.fontSize = v;
        safeSet('rvm_fsize', v);
        syncFsize();
      });
    });
  });
})();
"""

page = f"""<!DOCTYPE html>
<html lang="pl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Poradnik REAPER — Vest Media</title>
<meta name="description" content="Poradnik montażu podcastu w REAPERZE, przygotowany przez Vest Media dla uczestników warsztatów {EVENT}. Wersja dla niewidomych (NVDA) i dla słabowidzących (zrzuty ekranu).">
<meta name="author" content="Vest Media">
<meta name="robots" content="noindex, nofollow">
<style>{CSS}</style>
</head>
<body>
<div class="skip"><a href="#tresc-glowna">Przejdź do treści</a></div>

<header class="top-bar" role="banner">
  <div class="top-bar-inner">
    <h1>Poradnik montażu podcastu w REAPERZE</h1>
    <p class="tagline">Materiał Vest Media dla uczestników warsztatów „{EVENT}".</p>
    <div class="a11y-bar" role="toolbar" aria-label="Ustawienia wyświetlania">
      <button type="button" id="theme-toggle" aria-pressed="false">🌙 Tryb ciemny</button>
      <span class="a11y-label">Rozmiar tekstu:</span>
      <button type="button" data-fsize="100">A</button>
      <button type="button" data-fsize="115">A+</button>
      <button type="button" data-fsize="130">A++</button>
    </div>
    <nav class="version-switch" aria-label="Wybór wersji poradnika">
      <button type="button" class="version-btn" data-panel="nv" aria-pressed="false">Dla niewidomych</button>
      <button type="button" class="version-btn" data-panel="lv" aria-pressed="false">Dla słabowidzących</button>
    </nav>
  </div>
</header>

<main id="tresc-glowna" tabindex="-1">
  <div id="panel-choose" class="guide-panel">
    <div class="wrap">
      <p class="notice" role="note">Wybierz wersję poradnika przyciskiem powyżej. W każdej chwili możesz przełączyć się na drugą — strona się nie przeładowuje.</p>
      <div class="choices">
        <button type="button" class="choice-btn" data-panel="nv">
          <span class="eyebrow">Wersja</span>
          <span class="title">Dla niewidomych</span>
          <span class="desc">Montaż z klawiatury, z REAPEREM, rozszerzeniem OSARA i czytnikiem ekranu NVDA. Każdy krok opisuje skróty klawiszowe i to, co mówi NVDA.</span>
        </button>
        <button type="button" class="choice-btn" data-panel="lv">
          <span class="eyebrow">Wersja</span>
          <span class="title">Dla słabowidzących</span>
          <span class="desc">Montaż ze zrzutami ekranu — czerwone ramki i strzałki pokazują, co kliknąć. Duża czcionka, wysoki kontrast, tryb ciemny i powiększenie tekstu w pasku na górze.</span>
        </button>
      </div>
    </div>
  </div>

  {nv_panel}
  {lv_panel}
</main>

<script>{SCRIPT}</script>
</body>
</html>
"""

open(OUT, "w", encoding="utf-8").write(page)
print("OK", len(page), "bytes")
