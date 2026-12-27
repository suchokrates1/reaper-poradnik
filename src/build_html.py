import re, unicodedata, html, os
import markdown

_HERE = os.path.dirname(os.path.abspath(__file__))
_TMP = os.path.join(_HERE, "..", "build-tmp")
os.makedirs(_TMP, exist_ok=True)
SRC = os.path.join(_HERE, "reaper-podcast-instrukcja-sprawdzona.md")
OUT = os.path.join(_TMP, "poradnik-reaper-osara-nvda-podcast.html")

TITLE = "Montaż podcastu w REAPERZE z OSARA i NVDA"
SUB = "Poradnik obsługi z klawiatury, krok po kroku"
EVENT = "Nagrywaj ShareOko"
MAIL = "kontakt@vestmedia.pl"
SITE = "https://vestmedia.pl"

text = open(SRC, encoding="utf-8").read()

# Wcięcia list zagnieżdżonych: 3 spacje -> 4 (python-markdown)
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

# Podział na rozdziały (## ...)
parts = re.split(r"(?m)^## ", text)
head = parts[0]
chapters = []
for p in parts[1:]:
    title, _, body = p.partition("\n")
    chapters.append((title.strip(), body))

# Pomijamy pierwszy nagłówek H1 i wstęp z pliku źródłowego
intro = re.sub(r"(?m)^# .*\n", "", head).strip()

md = markdown.Markdown(extensions=["tables", "sane_lists"])

def render(body):
    md.reset()
    h = md.convert(body)
    h = h.replace("<th>", '<th scope="col">')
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

toc_items = []   # (chapter id, title, [(h3 id, h3 title)])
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
    h = h.replace("<table>", "<table><caption>Sposoby poruszania się po osi czasu</caption>")
    toc_items.append((cid, title, subs))
    sections_html.append((cid, title, h))

# Rozdziały pomocnicze
INTRO_TITLE = "Jak korzystać z tego poradnika"
how_html = """
<p>Ten dokument jest zbudowany tak, żeby czytnik ekranu mógł po nim sprawnie skakać. Poniżej skróty NVDA, które się tu przydadzą (w trybie czytania dokumentu, nie w polu edycji):</p>
<ul>
<li><kbd>H</kbd> i <kbd>Shift+H</kbd>: następny i poprzedni nagłówek. Rozdziały to nagłówki poziomu 2, podrozdziały poziomu 3.</li>
<li><kbd>2</kbd> i <kbd>3</kbd>: następny nagłówek poziomu 2 (rozdział) lub 3 (podrozdział). <kbd>Shift+2</kbd> i <kbd>Shift+3</kbd>: poprzedni.</li>
<li><kbd>D</kbd> i <kbd>Shift+D</kbd>: następny i poprzedni obszar strony (nawigacja, treść główna, stopka).</li>
<li><kbd>K</kbd>: następny link. Na końcu każdego rozdziału jest link „Powrót do spisu treści".</li>
<li><kbd>T</kbd>: następna tabela. <kbd>L</kbd>: następna lista. <kbd>I</kbd>: następny element listy.</li>
<li><kbd>NVDA+F7</kbd>: lista nagłówków, linków i obszarów w jednym oknie z wyszukiwaniem.</li>
</ul>
<p>Na samym początku strony są dwa linki „Przejdź do …", a każdy rozdział kończy się nawigacją: powrót do spisu, poprzedni i następny rozdział.</p>
<h3 id="oznaczenia" tabindex="-1">Oznaczenia w treści</h3>
<ul>
<li>Skróty klawiszowe są zapisane tak: <kbd>Ctrl+Shift+J</kbd>. Znak plus oznacza naciśnięcie klawiszy jednocześnie.</li>
<li>Tekst w cudzysłowie lub w nawiasie „NVDA: …" to to, co czytnik ekranu faktycznie powiedział podczas sprawdzania w REAPERZE.</li>
<li>Wszystkie opisane sekwencje zostały sprawdzone w praktyce. Efekty dźwiękowe (odszumianie, przyciszanie muzyki, fade, głośność końcowa) zmierzono na wyrenderowanych plikach.</li>
<li>Poradnik opisuje REAPER w wersji 7.82 z rozszerzeniem OSARA, NVDA w wersji polskiej i układ klawiatury Windows (polski programisty). Jeśli używasz innej wersji lub innych skrótów, część numerów Tabów i skrótów może się różnić.</li>
</ul>
"""

LEGAL_TITLE = "Informacje prawne i kontakt"
legal_html = f"""
<p><strong>© 2026 Vest Media. Wszelkie prawa zastrzeżone.</strong></p>
<p>Poradnik „{html.escape(TITLE)}" został przygotowany przez firmę Vest Media wyłącznie na potrzeby uczestników warsztatów „{EVENT}".</p>
<h3 id="prawa" tabindex="-1">Prawa autorskie</h3>
<p>Wszelkie prawa do poradnika, w tym autorskie prawa majątkowe do jego treści, układu i sposobu opisu, przysługują wyłącznie Vest Media.</p>
<h3 id="zasady-uzytku" tabindex="-1">Zasady korzystania</h3>
<ul>
<li>Poradnik jest udostępniany wyłącznie uczestnikom warsztatów „{EVENT}" do ich własnego, osobistego użytku.</li>
<li>Bez uprzedniej pisemnej zgody Vest Media nie wolno go kopiować, rozpowszechniać, publikować, przesyłać ani udostępniać osobom trzecim, a także wykorzystywać w celach komercyjnych, szkoleniowych lub w opracowaniach własnych, w całości ani we fragmentach.</li>
<li>Uczestnik może zachować dla siebie jedną kopię poradnika i drukować go na własne potrzeby.</li>
</ul>
<h3 id="zastrzezenia" tabindex="-1">Zastrzeżenia</h3>
<p>REAPER, OSARA i NVDA oraz inne wymienione nazwy należą do ich właścicieli i są użyte wyłącznie w celach informacyjnych. Poradnik nie jest oficjalnym materiałem żadnego z tych projektów. Opisane postępowanie sprawdzono w konfiguracji autora; Vest Media nie gwarantuje, że identyczny wynik uzyskasz w innej wersji programu lub z innymi ustawieniami.</p>
<h3 id="kontakt" tabindex="-1">Kontakt</h3>
<ul>
<li>Strona internetowa: <a href="{SITE}">Vest Media, vestmedia.pl</a></li>
<li>E-mail: <a href="mailto:{MAIL}">{MAIL}</a></li>
</ul>
<p>Zgłoszenia błędów, pytania i prośby o zgodę na inne wykorzystanie poradnika prosimy kierować na powyższy adres.</p>
"""

# Kolejność rozdziałów do nawigacji
all_chapters = [("jak-korzystac", INTRO_TITLE, how_html)]
all_chapters += sections_html
all_chapters.append(("informacje-prawne", LEGAL_TITLE, legal_html))

# Spis treści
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

# Sekcje końcowe z nawigacją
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
<meta name="description" content="Poradnik montażu podcastu w REAPERZE z OSARA i NVDA, przygotowany przez Vest Media dla uczestników warsztatów {EVENT}.">
<meta name="author" content="Vest Media">
<meta name="robots" content="noindex, nofollow">
<style>
:root {{ --bg:#ffffff; --fg:#111111; --muted:#444444; --link:#0b3d91; --accent:#0b3d91; --border:#767676; --codebg:#eef1f6; --focus:#b45f00; }}
@media (prefers-color-scheme: dark) {{ :root {{ --bg:#121212; --fg:#f2f2f2; --muted:#c8c8c8; --link:#9ec5ff; --accent:#9ec5ff; --border:#8a8a8a; --codebg:#222a36; --focus:#ffb454; }} }}
html {{ scroll-behavior:smooth; }}
@media (prefers-reduced-motion: reduce) {{ html {{ scroll-behavior:auto; }} }}
body {{ margin:0; background:var(--bg); color:var(--fg); font:1.125rem/1.65 system-ui, "Segoe UI", Arial, sans-serif; }}
.wrap {{ max-width:48rem; margin:0 auto; padding:0 1rem 3rem; }}
a {{ color:var(--link); text-underline-offset:0.15em; }}
a:hover {{ text-decoration-thickness:0.15em; }}
:focus-visible {{ outline:3px solid var(--focus); outline-offset:3px; }}
.skip a {{ position:absolute; left:-999rem; top:0; background:var(--bg); color:var(--fg); padding:0.75rem 1rem; border:3px solid var(--accent); z-index:10; }}
.skip a:focus {{ left:0.5rem; top:0.5rem; }}
header[role=banner], .site-header {{ border-bottom:3px solid var(--accent); padding:1.5rem 0 1rem; margin-bottom:1.5rem; }}
h1 {{ font-size:2rem; line-height:1.25; margin:0 0 0.5rem; }}
h2 {{ font-size:1.6rem; line-height:1.3; margin:2.5rem 0 1rem; padding-top:1rem; border-top:2px solid var(--border); scroll-margin-top:1rem; }}
h3 {{ font-size:1.3rem; line-height:1.35; margin:2rem 0 0.75rem; scroll-margin-top:1rem; }}
p, li {{ max-width:42rem; }}
li {{ margin:0.4rem 0; }}
kbd, code {{ font-family:Consolas, "Courier New", monospace; font-size:0.95em; background:var(--codebg); border:1px solid var(--border); border-radius:0.25rem; padding:0.05em 0.35em; }}
table {{ border-collapse:collapse; width:100%; margin:1rem 0; font-size:1rem; }}
caption {{ text-align:left; font-weight:bold; padding:0.5rem 0; }}
th, td {{ border:1px solid var(--border); padding:0.5rem 0.6rem; text-align:left; vertical-align:top; }}
th {{ background:var(--codebg); }}
.table-wrap {{ overflow-x:auto; }}
.notice {{ border:2px solid var(--accent); border-radius:0.5rem; padding:0.75rem 1rem; margin:1rem 0; }}
.toc, .toc ul {{ padding-left:1.4rem; }}
.toc > li {{ margin:0.6rem 0; font-weight:600; }}
.toc ul li {{ font-weight:400; margin:0.25rem 0; }}
.chapnav {{ margin-top:2rem; padding-top:1rem; border-top:1px dashed var(--border); }}
.chapnav ul {{ list-style:none; padding:0; margin:0; }}
.chapnav li {{ margin:0.5rem 0; }}
footer {{ border-top:3px solid var(--accent); margin-top:3rem; padding-top:1rem; font-size:1rem; color:var(--muted); }}
@media print {{ .skip, .chapnav {{ display:none; }} a {{ color:inherit; }} }}
</style>
</head>
<body>
<div class="skip"><a href="#tresc">Przejdź do treści</a> <a href="#spis-tresci">Przejdź do spisu treści</a></div>
<div class="wrap">
<header class="site-header">
<h1>{html.escape(TITLE)}</h1>
<p>{html.escape(SUB)}. REAPER 7.82, OSARA, NVDA, Windows.</p>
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
</body>
</html>
"""
# owinięcie tabeli, żeby na wąskim ekranie się przewijała
page = page.replace("<table>", '<div class="table-wrap"><table>').replace("</table>", "</table></div>")
open(OUT, "w", encoding="utf-8").write(page)
print("OK", len(page), "chapters", n)
