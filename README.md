# Poradnik REAPER (reaper.vestmedia.pl)

Poradnik montażu podcastu w REAPERZE dla uczestników warsztatów „Nagrywaj ShareOko" (Vest Media).
Jedna strona z przełącznikiem wersji: dla niewidomych (NVDA/OSARA) i dla słabowidzących (zrzuty ekranu).

## Struktura

- `src/` — źródła poradników (Markdown) i skrypty budujące HTML
  - `reaper-podcast-instrukcja-sprawdzona.md` — treść wersji dla niewidomych
  - `reaper-podcast-slabowidzacy.md` — treść wersji dla słabowidzących
  - `figs/` — 47 zrzutów ekranu z czerwonymi ramkami/strzałkami (do wersji dla słabowidzących)
  - `build_html.py` — buduje samodzielny HTML wersji dla niewidomych
  - `build_html_lv.py` — buduje HTML wersji dla słabowidzących; zrzuty z `figs/` i `zoomctx/` zapisuje jako pliki do `deploy/site/images/` i linkuje przez `<img src>` z `loading="lazy"` (nie osadza już base64)
  - `build_combined.py` — łączy obie wersje w jeden plik `deploy/site/index.html` (przełącznik w nagłówku, tryb ciemny, A/A+/A++)
- `deploy/` — to, co faktycznie stoi na serwerze (kontener nginx na Dellu)
  - `nginx.conf`, `docker-compose.yml`
  - `site/index.html` — wygenerowana strona (wynik `build_combined.py`, ~195 KB)
  - `site/images/` — zrzuty jako osobne pliki (wynik buildu, ładowane leniwie i cache'owane 30 dni)

## Budowanie

Wymaga pakietu `markdown` (`pip install markdown`).

```
cd src
python3 build_html.py        # -> build-tmp/ (wersja dla niewidomych, plik pośredni)
python3 build_html_lv.py     # -> build-tmp/ + zrzuty do deploy/site/images/
python3 build_combined.py    # -> deploy/site/index.html
```

Skrypty używają ścieżek względem repo — budują bez żadnych zmian. Pliki pośrednie trafiają do `build-tmp/` (ignorowane przez git). Build zapisuje zrzuty jako osobne pliki w `deploy/site/images/`; katalog docelowy można nadpisać zmienną `REAPER_IMG_OUT`.

## Wdrożenie

Serwowane przez kontener `nginx:alpine` na Dellu (`docker-compose.yml` w `deploy/`), katalog `deploy/site/` montowany jako `/usr/share/nginx/html` (tylko do odczytu). Po zbudowaniu nowej wersji wystarczy zsynchronizować cały `deploy/site/` (`index.html` + `images/`) na serwer — kontener od razu serwuje nową treść. `nginx.conf` ustawia cache obrazków na 30 dni.
