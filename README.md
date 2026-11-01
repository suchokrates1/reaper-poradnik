# Poradnik REAPER (reaper.vestmedia.pl)

Poradnik montażu podcastu w REAPERZE dla uczestników warsztatów „Nagrywaj ShareOko" (Vest Media).
Jedna strona z przełącznikiem wersji: dla niewidomych (NVDA/OSARA) i dla słabowidzących (zrzuty ekranu).

## Struktura

- `src/` — źródła poradników (Markdown) i skrypty budujące HTML
  - `reaper-podcast-instrukcja-sprawdzona.md` — treść wersji dla niewidomych
  - `reaper-podcast-slabowidzacy.md` — treść wersji dla słabowidzących
  - `figs/` — 47 zrzutów ekranu z czerwonymi ramkami/strzałkami (do wersji dla słabowidzących)
  - `build_html.py` — buduje samodzielny HTML wersji dla niewidomych
  - `build_html_lv.py` — buduje samodzielny HTML wersji dla słabowidzących (osadza `figs/*.jpg` jako base64)
  - `build_combined.py` — łączy obie wersje w jeden plik `deploy/site/index.html` (przełącznik w nagłówku, tryb ciemny, A/A+/A++)
- `deploy/` — to, co faktycznie stoi na serwerze (kontener nginx na Dellu)
  - `nginx.conf`, `docker-compose.yml`
  - `site/index.html` — wygenerowana strona (wynik `build_combined.py`)

## Budowanie

```
cd src
python3 build_html.py        # -> poradnik niewidomi (plik tymczasowy, do odczytu przez build_combined.py)
python3 build_html_lv.py     # -> poradnik słabowidzący (plik tymczasowy)
python3 build_combined.py    # -> deploy/site/index.html
```

Ścieżki wejścia/wyjścia w skryptach obecnie wskazują na `/mnt/user-data/outputs/...` (środowisko, w którym poradnik powstał) — przy budowaniu lokalnie trzeba je podmienić na ścieżki w tym repo.

## Wdrożenie

Serwowane przez kontener `nginx:alpine` na Dellu (`docker-compose.yml` w `deploy/`), katalog `deploy/site/` montowany jako `/usr/share/nginx/html` (tylko do odczytu). Po zbudowaniu nowej wersji `index.html` wystarczy podmienić plik w `deploy/site/` na serwerze — kontener od razu serwuje nową treść.
