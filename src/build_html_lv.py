import re, unicodedata, html, base64, os
import markdown
import zoom_assets

_HERE = os.path.dirname(os.path.abspath(__file__))
_TMP = os.path.join(_HERE, "..", "build-tmp")
os.makedirs(_TMP, exist_ok=True)
SRC = os.path.join(_HERE, "reaper-podcast-slabowidzacy.md")
OUT = os.path.join(_TMP, "poradnik-reaper-slabowidzacy.html")
FIGS_DIR = _HERE  # markdown references figs/NAME.jpg relative to this

TITLE = "Montaż podcastu w REAPERZE — poradnik dla słabowidzących"
SUB = "Poradnik ze zrzutami ekranu, krok po kroku"
EVENT = "Nagrywaj ShareOko"
MAIL = "kontakt@vestmedia.pl"
SITE = "https://vestmedia.pl"

text = open(SRC, encoding="utf-8").read()

def fix_indent(line):
    m = re.match(r"^( +)", line)
    if not m:
        return line
    n = len(m.group(1))
    return " " * (n + n // 3) + line[n:]
text = "\n".join(fix_indent(l) for l in text.split("\n"))

def slugify(s):
    s = unicodedata.normalize("NFKD", s.replace("ł", "l").replace("Ł", "L"))
    s = "".join(c for c in s if not unicodedata.combining(c))
    s = re.sub(r"[^a-zA-Z0-9]+", "-", s).strip("-").lower()
    return s[:60] or "sekcja"

parts = re.split(r"(?m)^## ", text)
head = parts[0]
chapters = []
for p in parts[1:]:
    title, _, body = p.partition("\n")
    chapters.append((title.strip(), body))

intro = re.sub(r"(?m)^# .*\n", "", head).strip()

md = markdown.Markdown(extensions=["tables", "sane_lists"])

import shutil
IMG_OUT = os.environ.get("REAPER_IMG_OUT") or os.path.join(_HERE, "..", "deploy", "site", "images")
def embed_images(h):
    def repl(m):
        src = m.group(1)                      # np. figs/NAME.jpg
        path = os.path.join(FIGS_DIR, src)
        base = os.path.basename(src)
        os.makedirs(IMG_OUT, exist_ok=True)
        shutil.copyfile(path, os.path.join(IMG_OUT, base))
        return f'src="images/{base}"'
    return re.sub(r'src="(figs/[^"]+)"', repl, h)

def render(body):
    md.reset()
    h = md.convert(body)
    h = h.replace("<th>", '<th scope="col">')
    h = zoom_assets.replace_fig_imgs(h)
    h = re.sub(r'<a href="(https?://[^"]+)"', r'<a href="\1" target="_blank" rel="noopener noreferrer"', h)
    return h

used = set()
def uid(base):
    b = base
    i = 2
    while b in used:
        b = f"{base}-{i}"
        i += 1
    used.add(b)
    return b

toc_items = []
sections_html = []

for idx, (title, body) in enumerate(chapters):
    cid = uid("rozdzial-" + slugify(title))
    h = render(body)
    subs = []
    def repl(m):
        t = re.sub(r"<[^>]+>", "", m.group(1))
        sid = uid(cid + "-" + slugify(t))
        subs.append((sid, html.unescape(t)))
        return f'<h3 id="{sid}" tabindex="-1">{m.group(1)}</h3>'
    h = re.sub(r"<h3>(.*?)</h3>", repl, h)
    toc_items.append((cid, title, subs))
    sections_html.append((cid, title, h))

INTRO_TITLE = "Jak korzystać z tego poradnika"
how_html = """
<p>Ten poradnik jest zbudowany tak, żeby dobrze czytało się go przy powiększonym tekście i dużym kontraście. Każdy krok jest krótki, a przy większości kroków jest zrzut ekranu z czerwoną ramką i strzałką pokazującą dokładnie, co kliknąć. Numer przy strzałce (①, ②, ③…) pokazuje kolejność czynności, jeśli na jednym zrzucie jest więcej niż jedno miejsce do kliknięcia.</p>
<h3 id="oznaczenia" tabindex="-1">Oznaczenia w treści</h3>
<ul>
<li>Nazwy przycisków, pól i menu są pogrubione, np. <strong>Render 1 file</strong>.</li>
<li>Skróty klawiszowe, które zostały w tekście (bo są krótsze niż klikanie), są zapisane tak: <kbd>Ctrl+Z</kbd>.</li>
<li>Wszystkie opisane kroki zostały sprawdzone w praktyce — każdy przeszedłem w otwartym REAPERZE na własnym komputerze i zrobiłem zrzut ekranu z tego samego miejsca, które opisuję.</li>
<li>Poradnik opisuje REAPER w wersji 7.82, Windows. W nowszej wersji programu wygląd okien może się nieznacznie różnić, ale nazwy przycisków i pól powinny być takie same.</li>
<li>Na górze strony jest pasek z przyciskami: <strong>🌙 Tryb ciemny</strong> przełącza kolory strony niezależnie od ustawień systemu, a trzy przyciski <strong>A / A+ / A++</strong> powiększają tekst na całej stronie. Oba ustawienia zapamiętują się w przeglądarce.</li>
</ul>
"""

LEGAL_TITLE = "Informacje prawne i kontakt"
legal_html = f"""
<p><strong>© 2026 Vest Media. Wszelkie prawa zastrzeżone.</strong></p>
<p>Poradnik „{html.escape(TITLE)}" został przygotowany przez firmę Vest Media wyłącznie na potrzeby uczestników warsztatów „{EVENT}".</p>
<h3 id="prawa" tabindex="-1">Prawa autorskie</h3>
<p>Wszelkie prawa do poradnika, w tym autorskie prawa majątkowe do jego treści, zrzutów ekranu, układu i sposobu opisu, przysługują wyłącznie Vest Media.</p>
<h3 id="zasady-uzytku" tabindex="-1">Zasady korzystania</h3>
<ul>
<li>Poradnik jest udostępniany wyłącznie uczestnikom warsztatów „{EVENT}" do ich własnego, osobistego użytku.</li>
<li>Bez uprzedniej pisemnej zgody Vest Media nie wolno go kopiować, rozpowszechniać, publikować, przesyłać ani udostępniać osobom trzecim, a także wykorzystywać w celach komercyjnych, szkoleniowych lub w opracowaniach własnych, w całości ani we fragmentach.</li>
<li>Uczestnik może zachować dla siebie jedną kopię poradnika i drukować go na własne potrzeby.</li>
</ul>
<h3 id="zastrzezenia" tabindex="-1">Zastrzeżenia</h3>
<p>REAPER, SWS, OSARA oraz inne wymienione nazwy należą do ich właścicieli i są użyte wyłącznie w celach informacyjnych. Poradnik nie jest oficjalnym materiałem żadnego z tych projektów. Opisane postępowanie sprawdzono w konfiguracji autora; Vest Media nie gwarantuje identycznego wyniku w innej wersji programu lub z innymi ustawieniami.</p>
<h3 id="kontakt" tabindex="-1">Kontakt</h3>
<ul>
<li>Strona internetowa: <a href="{SITE}">Vest Media, vestmedia.pl</a></li>
<li>E-mail: <a href="mailto:{MAIL}">{MAIL}</a></li>
</ul>
<p>Zgłoszenia błędów, pytania i prośby o zgodę na inne wykorzystanie poradnika prosimy kierować na powyższy adres.</p>
"""

all_chapters = [("jak-korzystac", INTRO_TITLE, how_html)]
all_chapters += sections_html
all_chapters.append(("informacje-prawne", LEGAL_TITLE, legal_html))

toc_parts = ['<ol class="toc">']
toc_parts.append(f'<li><a href="#jak-korzystac">{INTRO_TITLE}</a></li>')
for cid, title, subs in toc_items:
    toc_parts.append(f'<li><a href="#{cid}">{html.escape(title)}</a>')
    if subs:
        toc_parts.append('<ul>')
        for sid, st in subs:
            toc_parts.append(f'<li><a href="#{sid}">{html.escape(st)}</a></li>')
        toc_parts.append('</ul>')
    toc_parts.append('</li>')
toc_parts.append(f'<li><a href="#informacje-prawne">{LEGAL_TITLE}</a></li>')
toc_parts.append('</ol>')
toc_html = "\n".join(toc_parts)

body_sections = []
n = len(all_chapters)
for i, (cid, title, h) in enumerate(all_chapters):
    links = ['<li><a href="#spis-tresci">Powrót do spisu treści</a></li>']
    if i > 0:
        pc, pt, _ = all_chapters[i - 1]
        links.append(f'<li><a href="#{pc}">Poprzedni rozdział: {html.escape(pt)}</a></li>')
    if i < n - 1:
        nc, nt, _ = all_chapters[i + 1]
        links.append(f'<li><a href="#{nc}">Następny rozdział: {html.escape(nt)}</a></li>')
    nav = f'<nav class="chapnav" aria-label="Nawigacja po rozdziale: {html.escape(title)}"><ul>' + "".join(links) + "</ul></nav>"
    body_sections.append(
        f'<section aria-labelledby="{cid}"><h2 id="{cid}" tabindex="-1">{html.escape(title)}</h2>\n{h}\n{nav}</section>'
    )

intro_html = render(intro) if intro else ""

page = f"""<!DOCTYPE html>
<html lang="pl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(TITLE)} | Vest Media</title>
<meta name="description" content="Poradnik montażu podcastu w REAPERZE ze zrzutami ekranu, przygotowany przez Vest Media dla uczestników warsztatów {EVENT}.">
<meta name="author" content="Vest Media">
<meta name="robots" content="noindex, nofollow">
<style>
:root {{ --bg:#ffffff; --fg:#111111; --muted:#3a3a3a; --link:#0b3d91; --accent:#0b3d91; --border:#767676; --codebg:#eef1f6; --focus:#b45f00; --imgborder:#c0392b; }}
@media (prefers-color-scheme: dark) {{ :root {{ --bg:#121212; --fg:#f6f6f6; --muted:#d8d8d8; --link:#9ec5ff; --accent:#9ec5ff; --border:#8a8a8a; --codebg:#222a36; --focus:#ffb454; --imgborder:#ff6b5b; }} }}
html {{ scroll-behavior:smooth; }}
@media (prefers-reduced-motion: reduce) {{ html {{ scroll-behavior:auto; }} }}
body {{ margin:0; background:var(--bg); color:var(--fg); font:1.25rem/1.7 system-ui, "Segoe UI", Arial, sans-serif; }}
.wrap {{ max-width:52rem; margin:0 auto; padding:0 1.25rem 3rem; }}
a {{ color:var(--link); text-underline-offset:0.15em; }}
a:hover {{ text-decoration-thickness:0.18em; }}
:focus-visible {{ outline:4px solid var(--focus); outline-offset:3px; }}
.skip a {{ position:absolute; left:-999rem; top:0; background:var(--bg); color:var(--fg); padding:0.85rem 1.1rem; border:3px solid var(--accent); z-index:10; font-size:1.1rem; }}
.skip a:focus {{ left:0.5rem; top:0.5rem; }}
header[role=banner], .site-header {{ border-bottom:4px solid var(--accent); padding:1.75rem 0 1.25rem; margin-bottom:1.75rem; }}
h1 {{ font-size:2.3rem; line-height:1.25; margin:0 0 0.6rem; }}
h2 {{ font-size:1.85rem; line-height:1.3; margin:2.75rem 0 1.1rem; padding-top:1.1rem; border-top:3px solid var(--border); scroll-margin-top:1rem; }}
h3 {{ font-size:1.45rem; line-height:1.35; margin:2.1rem 0 0.85rem; scroll-margin-top:1rem; }}
p, li {{ max-width:44rem; }}
li {{ margin:0.5rem 0; }}
kbd, code {{ font-family:Consolas, "Courier New", monospace; font-size:0.95em; background:var(--codebg); border:1px solid var(--border); border-radius:0.3rem; padding:0.08em 0.4em; }}
table {{ border-collapse:collapse; width:100%; margin:1rem 0; font-size:1.05rem; }}
th, td {{ border:1px solid var(--border); padding:0.6rem 0.7rem; text-align:left; vertical-align:top; }}
th {{ background:var(--codebg); }}
.table-wrap {{ overflow-x:auto; }}
.notice {{ border:3px solid var(--accent); border-radius:0.6rem; padding:0.9rem 1.1rem; margin:1.1rem 0; }}
.toc, .toc ul {{ padding-left:1.5rem; }}
.toc > li {{ margin:0.7rem 0; font-weight:700; }}
.toc ul li {{ font-weight:400; margin:0.3rem 0; }}
.chapnav {{ margin-top:2.25rem; padding-top:1.1rem; border-top:2px dashed var(--border); }}
.chapnav ul {{ list-style:none; padding:0; margin:0; }}
.chapnav li {{ margin:0.6rem 0; font-size:1.1rem; }}
footer {{ border-top:4px solid var(--accent); margin-top:3.5rem; padding-top:1.1rem; font-size:1.05rem; color:var(--muted); }}
figure {{ margin:1.1rem 0 1.6rem; }}
img.fig {{ display:block; max-width:100%; height:auto; border:3px solid var(--imgborder); border-radius:0.4rem; box-shadow:0 2px 10px rgba(0,0,0,0.18); }}
@media print {{ .skip, .chapnav {{ display:none; }} a {{ color:inherit; }} img.fig {{ max-width:100%; }} }}
{zoom_assets.CSS_SNIPPET}
</style>
</head>
<body>
<div class="skip"><a href="#tresc">Przejdź do treści</a> <a href="#spis-tresci">Przejdź do spisu treści</a></div>
<div class="wrap">
<header class="site-header">
<h1>{html.escape(TITLE)}</h1>
<p>{html.escape(SUB)}. REAPER 7.82, Windows.</p>
<p class="notice" role="note"><strong>Materiał dla uczestników warsztatów „{EVENT}".</strong> Przygotowany przez Vest Media, wszelkie prawa zastrzeżone. Wyłącznie do użytku uczestników warsztatów. Szczegóły w rozdziale <a href="#informacje-prawne">Informacje prawne i kontakt</a>. Kontakt: <a href="mailto:{MAIL}">{MAIL}</a>, <a href="{SITE}">vestmedia.pl</a>.</p>
</header>
<nav aria-label="Spis treści"><h2 id="spis-tresci" tabindex="-1">Spis treści</h2>
{toc_html}
</nav>
<main id="tresc" tabindex="-1">
{"".join(body_sections)}
</main>
<footer>
<p>© 2026 Vest Media. Wszelkie prawa zastrzeżone. Materiał wyłącznie dla uczestników warsztatów „{EVENT}".</p>
<p><a href="{SITE}">vestmedia.pl</a> | <a href="mailto:{MAIL}">{MAIL}</a> | <a href="#spis-tresci">Powrót do spisu treści</a></p>
</footer>
</div>
<script>{zoom_assets.JS_SNIPPET}</script>
</body>
</html>
"""
page = page.replace("<table>", '<div class="table-wrap"><table>').replace("</table>", "</table></div>")
open(OUT, "w", encoding="utf-8").write(page)
print("OK", len(page), "chapters", n)
