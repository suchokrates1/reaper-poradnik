# REAPER + OSARA + NVDA: montaż podcastu krok po kroku z klawiatury

Instrukcja jest sprawdzona w praktyce: REAPER 7.82/7.84, OSARA, NVDA (polski), Windows, keymapa używana na warsztatach. Każdą sekwencję przeszedłem w otwartym REAPERZE, spisałem, co mówi NVDA, a efekty dźwiękowe (odszumianie, normalizacja, przyciszanie muzyki, fade, głośność końcowa) zmierzyłem na wyrenderowanych plikach. Rozdział 11 (montaż wideo) doszedł później i jest sprawdzony osobno, na REAPERZE 7.84 z doinstalowanym FFmpeg — zob. 11.0.

## 0. Zasady, które obowiązują w całej instrukcji

- **Tab** w oknie wtyczki (albo w innym oknie z wieloma polami) idzie po kolei po kontrolkach. **W tej instrukcji nie liczymy, który to Tab z kolei.** Zamiast tego każdy krok mówi: „Tab, aż usłyszysz: «nazwa kontrolki»" — naciskasz Tab tyle razy, ile trzeba, i słuchasz, czy NVDA przeczytała już szukaną nazwę; po drodze mijasz inne kontrolki (komentarz, presety, suwaki), których nie ruszamy — nie trzeba zapamiętywać, co to za kontrolki, wystarczy je przeskoczyć. **Shift+Tab** cofa tą samą drogą, więc jeśli przejdziesz za daleko, po prostu wróć o jeden i sprawdź, co czyta NVDA.
- **Wartość liczbową** wpisujesz tak: Tab do pola edycji (NVDA: „pole edycji, zaznaczone …"), wpisujesz liczbę (zastępuje zaznaczoną), **Enter**. Enter nic nie mówi. Sprawdzenie: **Shift+Tab** na suwak, NVDA czyta nową wartość.
- **Ctrl+Shift+J** = gdzie jest kursor i czy gra. **Ctrl+Shift+Space** = co jest zaznaczone (item, zakres czasu).
- **Ctrl+Z** cofa. Jeśli coś pójdzie nie tak, cofaj i sprawdzaj Ctrl+Shift+Space.
- **Uwaga na pułapki skrótów w tej keymapie:**
  - **Alt+Lewo / Alt+Prawo** zmieniają **panoramę** zaznaczonej ścieżki (panorama to rozłożenie dźwięku między lewy i prawy głośnik; NVDA: „1% right"). Cofnięcie: Alt+Lewo aż do „center".
  - **L** to **blokada itemów** („locking on/off"), nie zapętlenie. Nie naciskaj przypadkiem.
  - **Ctrl+Prawo / Ctrl+Lewo** przechodzą do następnego/poprzedniego itemu **względem zaznaczonego itemu**, nie względem kursora. Po każdym skoku sprawdzaj Ctrl+Shift+Space.
- **Esc w oknie głównym kasuje zakres czasu i pętlę** (NVDA: „cleared time/loop selection"). Ustawiaj zakres tuż przed użyciem i nie naciskaj Esc po drodze. Esc w oknie wtyczki lub dialogu zamyka to okno i nie ma tego skutku.
- Ścieżki wybierasz strzałkami **Góra/Dół** (NVDA: „1 Mowa 2 items" = ścieżka 1, nazwa, liczba itemów).
- **Item** to pojedynczy kawałek nagrania na ścieżce. **Ścieżka** to „pasek", na którym leżą itemy; efekty (wtyczki) wkładasz na ścieżkę i działają na wszystkie jej itemy.

## 1. Przygotowanie projektu (jednorazowo)

1. Linijka w minutach i sekundach zamiast taktów: **Alt+V** (menu View), strzałka **Góra 5 razy** do „Time unit for ruler, rozwijane", **Prawo**, wybierasz „Minutes:Seconds" (Dół, Enter). NVDA: „minutes:seconds". Odtąd Ctrl+Shift+J mówi „0 min 12.500 sec".
2. Tryb ripple (to przesuwanie reszty nagrania po usunięciu fragmentu, żeby nie zostawała dziura): **Alt+Shift+P** przełącza po kolei: „ripple per-track" (przesuwa tylko ścieżkę, na której usuwasz) → „ripple all tracks" (przesuwa wszystkie ścieżki) → „ripple off" (nic się nie przesuwa, zostaje dziura). **Ctrl+Shift+P** tylko odczytuje aktualny tryb. Do wycinania z podcastu ustaw **„ripple all tracks"**, do przesuwania itemów **„ripple off"**.
3. Crossfade między itemami: **Alt+Shift+X** przełącza („crossfade on/off"), domyślnie włączony. Crossfade to krótkie, płynne przejście na styku dwóch itemów: jeden cichnie, a drugi narasta, więc w miejscu połączenia nie słychać kliknięcia ani „skoku" dźwięku.

## 2. Etap 1: nowa ścieżka, uzbrojenie, nagranie

**Najważniejsze: nagranie MUSI zaczynać się ciszą (tło pomieszczenia), minimum 3 do 5 sekund, zanim cokolwiek powiesz.** Z tej ciszy później zbudujemy profil szumu do odszumiania (profil szumu to „odcisk palca" tła, który wtyczka odejmie od całego nagrania). Długość ciszy może być różna w każdym nagraniu, nie musi wynosić dokładnie 5 s. Dlatego w etapie 2 nie zakładamy 5 s, tylko szukamy pierwszego słowa klawiszem Tab.

1. **Ctrl+Home**: kursor na początek (NVDA: „0.000 sec").
2. **Ctrl+T** (Twój skrót: wstaw ścieżkę i nazwij). NVDA: „pole edycji, pusta … Track name". Wpisz **Mowa**, **Enter** (NVDA: „okno"). Sprawdzenie: **Ctrl+Shift+Space** → „1 Mowa".
3. **F7**: uzbrojenie ścieżki, czyli przygotowanie jej do nagrywania (NVDA: „armed"). Kontrola: **Ctrl+Shift+F7** → „Armed: 1 Mowa".
4. **Tryb bez odsłuchu (żeby nie słyszeć siebie z opóźnieniem):** **F8 dwa razy**. F8 przełącza kolejno: „normal" → „not when playing" → „record monitor off" → „normal". Po dwóch naciśnięciach masz „record monitor off". Kontrola: **Ctrl+Shift+F8** → „Monitored: none".
5. **R**: start nagrywania (NVDA: „record"). Podczas nagrania **Ctrl+Shift+J** mówi np. „bar 6 beat 1 85%, recording" (przy linijce w minutach: czas nagrania). **Milcz przez te pierwsze 3 do 5 sekund**, potem mów.
6. **Spacja**: stop. Otwiera się okno „Select files to save or delete", fokus na „Save All" (Tab: Rename selected, Delete selected, Delete All). **Enter** zapisuje (NVDA: „stop"), kursor wraca na początek.
7. Sprawdzenie: **Ctrl+Prawo** → „trackview" + „1 01-Mowa-….wav".

## 3. Etap 2: cięcie, cisza jako osobny item, poruszanie się po osi czasu

### 3.1 Cisza jako osobny item (działa dla dowolnej długości ciszy)

1. Zaznacz item: Ctrl+Home, Ctrl+Prawo, sprawdź **Ctrl+Shift+Space** („1.1 mowa.wav").
2. **Tab** na zaznaczonym itemie skacze do **początku kolejnego słowa/dźwięku** (NVDA czyta czas, np. „5.108 sec"). Pierwszy Tab = początek pierwszego słowa. **Shift+Tab** cofa. Tab tylko przesuwa kursor, nie zmienia zaznaczenia.
3. **S**: cięcie w miejscu kursora (NVDA: „1 item added"). Zaznaczenie przechodzi na **prawy** kawałek (Ctrl+Shift+Space → „1.2 mowa.wav"). Lewy kawałek (od 0 do pierwszego słowa) to Twój **item ciszy**.
4. Powtarzaj Tab / S w kolejnych miejscach, żeby dzielić mowę na części.

**Gdy NVDA po S mówi „0 items added" („no items added"):** nic nie zostało przecięte. S tnie tylko **zaznaczony** item i tylko wtedy, gdy kursor stoi w jego obrębie. Dzieje się tak, kiedy kursor jest w innym itemie niż ten zaznaczony (np. przeskoczyłeś Ctrl+J albo strzałkami do innego kawałka, albo zaznaczenie przepadło po Ctrl+Z lub po innym cięciu). Sprawdziłem: zaznaczony był item 1.5, kursor stał w itemie 1.2, S powiedziało „0 items added" i nic się nie zmieniło.

**Rozwiązanie: klawisz A.** To akcja niestandardowa z keymapy warsztatowej, „Select and split item under edit or play cursor": **sama zaznacza item pod kursorem i od razu go tnie** (NVDA: „1 item added", a Ctrl+Shift+Space pokazuje, że zaznaczony jest teraz prawy kawałek). W tej samej sytuacji, w której S powiedziało „0 items added", A przecięło właściwy item. Jeśli więc S nie działa, naciśnij A, bez szukania zaznaczenia.

### 3.2 Przejścia między itemami

- **Ctrl+Prawo / Ctrl+Lewo**: następny/poprzedni item. NVDA: „2 mowa.wav 5.108 sec" (numer, nazwa, początek). Pamiętaj: względem zaznaczonego itemu.
- **Ctrl+Shift+Space** zawsze mówi, który item (ścieżka.numer) jest zaznaczony.
- **Ctrl+Shift+,** i **Ctrl+Shift+.**: kursor na początek / koniec zaznaczonego itemu.

### 3.3 Usunięcie fragmentu

1. Ustaw tryb ripple: **Alt+Shift+P** do „ripple all tracks" (reszta podcastu przesunie się i zasklepi dziurę) albo „ripple off" (dziura zostaje).
2. Zaznacz item i **Delete**. NVDA przy ripple: „1 item removed ripple all tracks is on". Bez ripple: „1 item removed", a długość projektu się nie zmienia (dziura).
3. Pomyłka: **Ctrl+Z** („undo Delete items").
4. Usunięcie ciszy z początku (po odszumieniu, rozdział 4): zaznacz item ciszy, Delete. Przy „ripple off" zostaje dziura, co nam nie szkodzi, bo mowę i tak ustawimy na osi (rozdział 5).

### 3.4 Odtwarzanie zaznaczonego itemu

**Ctrl+Alt+Spacja** (odtworzenie zaznaczonego itemu): w keymapie używanej na warsztatach to akcja „Transport: Play (stop at end of selected items, ignore loop selection)". Gra od kursora do końca zaznaczonego itemu i zatrzymuje się. Zaznacz item (Ctrl+Shift+Space kontroluje), **Ctrl+Shift+,** (kursor na początek itemu), **Ctrl+Alt+Spacja** (NVDA: „play"). Gra jeden raz, bez pętli, i ignoruje zakres pętli.

**Uwaga:** u autora poradnika ten skrót akurat nie reagował (prawdopodobnie przechwytuje go Windows jako Alt+Spacja, czyli menu systemowe okna); u uczestników warsztatów działa. Jeśli u Ciebie nic się nie dzieje, uruchom tę samą akcję z listy akcji (**F4**, wpisz „stop at end of selected", **Shift+Tab** do listy, **Enter**; NVDA: „play").

**Zapętlanie ciszy** (potrzebne tylko do odszumiania) opisuję tam, gdzie jest potrzebne: w rozdziale 4.2, przy ReaFIR. Nie ustawiaj go wcześniej, bo do samego cięcia i montażu nie jest nam potrzebne.

### 3.5 Poruszanie się po osi czasu (nie tylko skoki o 5 czy 10 s)

| Co | Klawisze | Co mówi NVDA / uwagi |
|---|---|---|
| Krok kursora | **Prawo / Lewo** | domyślnie 10 ms: „0.010 sec", „0.020 sec" |
| **Zmiana kroku strzałek** | **=** (większy), **-** (mniejszy) | „5 ms per keypress", „7 ms…" |
| Kolejne kroki po **=** | 3, 5, 7, 10, 25, 50, 75 ms; 100, 250, 500, 750 ms; **1 s, 5 s, 10 s, 30 s, 60 s** | po 60 s koniec skali; krok działa dla Prawo/Lewo |
| Przywrócenie 10 ms | **-** tyle razy, aż „10 ms per keypress" | z 60 s: 12 razy |
| 1 takt | **PageDown / PageUp** | przy 120 BPM = 2 s („2.225 sec") |
| 1 uderzenie | **Ctrl+PageDown / Ctrl+PageUp** | przy 120 BPM = 0,5 s |
| Dokładny czas | **Ctrl+J**, wpisz np. `2:30` albo `0:12.5`, Enter | NVDA: „0 min 12.500 sec" |
| Skok względny | **Ctrl+J**, wpisz `+10` lub `-5`, Enter | do przodu / do tyłu o sekundy |
| Początek itemu | **Ctrl+J**, `i` + czas | czas wewnątrz zaznaczonego itemu |
| Początek / koniec projektu | **Ctrl+Home** / **Ctrl+End** | |
| Item po itemie | **Ctrl+Prawo / Ctrl+Lewo** | względem zaznaczonego |
| Słowo po słowie | **Tab / Shift+Tab** na zaznaczonym itemie | skacze do początków dźwięków |

Skok o stałe 5 s: ustaw krok strzałek na „5 sec per keypress" (naciskaj **=** aż NVDA to powie) i używaj Prawo/Lewo.

## 4. Etap 3 i 4: efekty, jeden po drugim

Kolejność na ścieżce mowy: **normalizacja itemów → ReaFIR (odszumianie) → ReaGate (brama) → ReaEQ → ReaComp**. Efekty (wtyczki) działają jeden po drugim, w kolejności z listy FX.

### 4.0 Normalizacja (przed wtyczkami)

Normalizacja to wyrównanie głośności nagrania do wskazanej wartości. Używamy miary LUFS, czyli głośności tak, jak ją słyszy ucho (im bliżej zera, tym głośniej; −18 to spokojny poziom roboczy).

**Normalizujemy razem item ciszy i itemy z mową, jako jedną całość.** Powód: cisza ma szum. Gdyby item ciszy był normalizowany osobno, REAPER podciągnąłby go do poziomu mowy, a profil szumu zbudowany później z takiej ciszy nie pasowałby do mowy. Sprawdziłem pomiarem na pliku testowym:

- opcja „Normalize each item separately": cisza z −44,9 dB wzrosła do −20,6 dB (czyli o ok. 24 dB, szum zrobił się głośny jak mowa);
- opcja **„Normalize as if one long item"**: cisza i mowa zmieniły się o tyle samo (obie o −0,27 dB), a głośność całości wyniosła dokładnie −18,0 LUFS.

Kroki:

1. **Ctrl+Home**. Na tym etapie w projekcie jest tylko ścieżka z mową, więc **Ctrl+A** zaznacza wszystkie jej itemy: cichy item ciszy i itemy z mową (NVDA: np. „6 items selected").
2. **Ctrl+Shift+N**. NVDA: „Normalize Media Items, dialog … Normalize to: lista rozwijana, LUFS-I".
3. Przechodzimy Tabem przez poszczególne kontrolki:
    1. **Tab**: NVDA „pole edycji, zaznaczone -18.00". Wpisz **-18** (podcast na jedną osobę; to poziom przed miksem, końcowy poziom ustawisz osobno).
    2. **Tab**: NVDA „Adjust mono media an additional -3dB, pole wyboru, oznaczone". Zostaw.
    3. **Tab**: NVDA „lista rozwijana, Normalize each item separately". Tu zmieniamy: **Strzałka w dół**, NVDA „Normalize to loudest item", **Strzałka w dół** jeszcze raz, NVDA **„Normalize as if one long item"**. To ma być wybrane. (Okno pamięta ostatni wybór, więc następnym razem może od razu mówić „one long item". Zawsze sprawdź, co czyta NVDA.)
    4. **Tab**: NVDA „OK, przycisk". **Enter**. Wracasz do widoku ścieżek (NVDA: „trackview").

### 4.1 Dodawanie wtyczek: ogólne zasady (sprawdzone)

Wtyczka (efekt, FX) to program, który przetwarza dźwięk na ścieżce. Dodajesz je w oknie „Add FX", a potem pracujesz w oknie „FX".

1. **F** (Twój skrót „Track: View FX chain"). Gdy ścieżka **nie ma jeszcze FX**: od razu okno „Add FX to Track 1 "Mowa"". NVDA: „Search filter, lista rozwijana … pole edycji, zaznaczone <poprzedni filtr>".
2. Wpisz nazwę wtyczki (zastępuje zaznaczony tekst), np. **reafir**.
3. Naciśnij **Strzałkę w dół**. To przenosi zaznaczenie z pola wyszukiwania na listę wyników. NVDA czyta: **„List1, lista, ReaFir (FFT EQ+Dynamics Processor) (Cockos), 1 z 1"**. Sprawdź, że to ta wtyczka, o którą chodzi (przy kilku wynikach Strzałką w dół wybierasz właściwy).
4. **Enter**. Pojawia się okno „FX: Track 1 "Mowa"" z fokusem na liście: NVDA „List1, lista, VST: ReaFir (FFT EQ+Dynamics Processor) (Cockos), 1 z 1".
5. Sprawdziłem też, że **sam Enter** zaraz po wpisaniu nazwy (bez Strzałki w dół) dodaje pierwszy pasujący wynik. Strzałka w dół jest jednak pewniejsza, bo widzisz, co zostanie dodane.
6. **Dodanie kolejnej wtyczki** z okna FX: z listy wtyczek naciśnij **Shift+Tab, aż usłyszysz** „Add, przycisk" (po drodze usłyszysz jeszcze „Remove, przycisk" — to nie to). **Enter** → okno „Add FX to Track", wpisujesz nazwę, Strzałka w dół, Enter.
7. **Esc** zamyka okno FX (NVDA: „trackview"). Gdy ścieżka ma już FX, **F** otwiera okno FX (z listą), a nie dodawanie.

### 4.2 ReaFIR (odszumianie), krok po kroku

ReaFIR w trybie „Subtract" działa tak: najpierw „słucha" samego szumu tła (z ciszy na początku nagrania) i zapamiętuje jego widmo, a potem odejmuje ten szum od całego itemu.

**Najpierw w oknie głównym przygotuj pętlę ciszy.** Pętla jest potrzebna tylko tu: profil szumu buduje się, gdy wtyczka słucha ciszy, a cisza trwa kilka sekund, więc zapętlamy ją, żeby wtyczka słuchała przez 5 do 10 s bez przerwy.

1. **Musisz stać na itemie ciszy** (to ten pierwszy kawałek, przed pierwszym słowem; w rozdziale 3.1 powstaje jako lewy kawałek po pierwszym cięciu). Ctrl+Home, Ctrl+Prawo, sprawdź **Ctrl+Shift+Space**: item ciszy to np. „1.1 mowa.wav". Jeśli zaznaczony jest inny item, następne kroki zaznaczą zły zakres.
2. **Ctrl+Home**, **`[`** (NVDA: „set selection start"). Zaznacz item ciszy jeszcze raz, jeśli zaznaczenie się zmieniło (Ctrl+Shift+Space kontroluje), **Ctrl+Shift+.** (kursor na koniec itemu ciszy), **`]`**: NVDA „selected from start of project to cursor".
3. **Ctrl+Shift+Space** → np. „start 0 min 0.000 sec, end 0 min 5.108 sec, length 0 min 5.108 sec". Zakres obejmuje tylko ciszę.
4. **Ctrl+R**: pętla włączona (NVDA: „repeat on"). **Ctrl+Home**.
5. **Nie naciskaj Esc w oknie głównym po ustawieniu zakresu:** Esc kasuje zakres czasu i pętlę („cleared time/loop selection").

Teraz dodaj ReaFIR i ustaw tryb:

1. Naciskamy **F**, wpisujemy **reafir**, **Strzałka w dół** (NVDA: „List1, lista, ReaFir (FFT EQ+Dynamics Processor) (Cockos), 1 z 1"), **Enter**. Otwiera się okno FX, fokus na liście wtyczek (NVDA: „List1, lista, VST: ReaFir …, 1 z 1").
2. Naciskaj **Tab, aż usłyszysz** „ReaFir, grupa", „Mode:, lista rozwijana, EQ, zwinięte" (po drodze mijasz pole komentarza, listę presetów i kilka innych kontrolek wtyczki — niczego tam nie zmieniamy). Na liście „Mode:" naciśnij **Strzałkę w dół 4 razy**: NVDA kolejno „Gate", „Compressor", „Convolve L/R", **„Subtract"**. Zostaw Subtract (wybór zostaje po zejściu z listy).
3. Naciskaj **Tab dalej, aż usłyszysz** **„Automatically build noise profile (enable during noise), pole wyboru, nieoznaczone"** (po drodze: pole „Output Gain", suwak i pole edycji — pomijamy). To jest nasz cel. Ten checkbox pojawia się dopiero w trybie Subtract. (Kolejny Tab to już „Metering:, lista rozwijana, Average", czyli za checkboxem — jeśli go usłyszysz, cofnij się Shift+Tabem o jeden.)
4. **Spacja, Enter i NVDA+Enter nie przełączają tego checkboxa. Przełącza go Shift+Spacja** (NVDA: „oznaczone", ponowna Shift+Spacja: „nieoznaczone"). Sprawdzenie stanu: Shift+Tab i Tab z powrotem, NVDA czyta „oznaczone"/„nieoznaczone".

**Procedura zebrania profilu szumu (sprawdzona pomiarem):**

1. Okno wtyczki jest otwarte, pętla ciszy ustawiona (patrz wyżej), fokus stoi na checkboxie „Automatically build noise profile". (Jeśli wyszedłeś z okna, wejdź ponownie przez **F** i dojdź Tabem do tego checkboxa — patrz wyżej: Tab, aż usłyszysz „Automatically build noise profile".) Zaznacz go **Shift+Spacją** (NVDA: „oznaczone").
2. **Nie zamykaj okna wtyczki i nie wychodź z niego.** Naciśnij **Spacja**: w oknie FX klawisz Spacja uruchamia odtwarzanie projektu (NVDA: „play, repeat on"), czyli pętla ciszy gra, a profil szumu się buduje. Pozwól grać 5 do 10 sekund (kilka obiegów pętli). **Ctrl+Shift+J** działa także w oknie FX i mówi, gdzie jest kursor odtwarzania.
3. **Spacja** zatrzymuje odtwarzanie (NVDA: „stop"). Natychmiast **odznacz** checkbox **Shift+Spacją** (NVDA: „nieoznaczone"). Od tej chwili profil jest zamrożony. **Dopiero teraz zamknij okno (Esc).** Jeśli zamkniesz okno przy zaznaczonym checkboxie, ReaFIR może dalej zbierać profil z całego odtwarzanego materiału, także z mowy, i mowa zacznie być wycinana (sprawdziłem: przy takim błędzie poziom mowy w okolicy 9 do 11 s spadł z −19 dB do −39 dB).
4. **Wyłącz pętlę (Ctrl+R)** i odtwórz mowę. Pętla już nie jest potrzebna. Odszumianie działa na całym itemie i na całej ścieżce.
5. **Wynik pomiaru** (plik testowy z dodanym różowym szumem na poziomie −44,9 dB): w ciszy po odszumieniu −119 dB, a mowa praktycznie bez zmian (−18,95 dB przed, −19,36 dB po).
6. Zły profil (np. zebrany razem z mową): okno FX, **Shift+Tab** do listy wtyczek (NVDA: „List1, lista"), **Delete** usuwa zaznaczoną wtyczkę z łańcucha. Dodaj ReaFIR od nowa i powtórz procedurę.

Jeśli suwak „Output Gain" przypadkiem zmieniłeś Strzałką (np. do −3.8): od checkboxa profilu cofnij się **Shift+Tab, aż usłyszysz** „Output Gain (dB), pole edycji" i ustaw tam **0**, **Enter**.

### 4.3 ReaGate (brama szumów)

ReaGate to bramka szumów: gdy dźwięk jest cichszy od progu (np. szum między słowami), brama się zamyka i wycisza go; gdy mówisz, brama się otwiera.

1. W oknie FX: z listy **Shift+Tab 2 razy** (NVDA „Remove", „Add"), **Enter**, wpisujemy **reagate**, **Strzałka w dół** (NVDA: „List1, lista, ReaGate (Cockos), 1 z 1"), **Enter**. NVDA: „VST: ReaGate (Cockos), 2 z 2".
2. Naciskaj **Tab, aż usłyszysz** „Threshold (dB), pole edycji, zaznaczone -inf" (przy nim NVDA mówi jeszcze „ReaGate, grupa"; po drodze mijasz pole komentarza, presety i kilka innych kontrolek wtyczki — pomijamy je). **Threshold** to próg: poniżej tego poziomu brama się zamyka. Wpisz **-50**, **Enter**.
3. Naciskaj **Tab dalej, aż usłyszysz** „Hold (ms), pole edycji, zaznaczone 0" (po drodze: Pre-open, Attack — pomijamy). **Hold** to czas, jak długo brama zostaje otwarta po spadku poniżej progu, żeby nie uciąć końcówek słów. Wpisz **100**, **Enter**.
4. Naciskaj **Tab dalej, aż usłyszysz** „Release (ms), pole edycji, zaznaczone 100". **Release** to czas płynnego domykania bramy. Wpisz **250**, **Enter**.
5. Kontrola: Shift+Tab, NVDA „Release (ms), suwak, 250" (kolejne Shift+Tab cofają do „Threshold (dB), suwak, -50").
6. **-50 dB** to bezpieczny start (domyślnie „-inf" = brama zawsze otwarta). Jeśli ucina końcówki słów, obniż próg (np. −55).

### 4.4 ReaEQ (korekcja) — rozróżnienie męski/żeński głos

ReaEQ to korektor (equalizer): podbija lub obniża wybrane pasma częstotliwości. Dzięki temu możesz wyciąć dudnienie, zmniejszyć „zmulenie" głosu i dodać mu czytelności. Każde pasmo ma: typ filtra (Type), częstotliwość środkową (Frequency, w Hz), wzmocnienie (Gain, w dB) i szerokość (Bandwidth, w oktawach). Domyślnie: pasmo 1 „Low Shelf" 100 Hz; pasmo 2 „Band" 300 Hz 0 dB BW 2.00; pasmo 3 „Band" 1000 Hz 0 dB BW 2.00. Typy na liście „Type:" (strzałka w dół): Low Shelf → High Shelf → Band → Low Pass → **High Pass (4 razy w dół)** → All Pass → Notch.

**Pasmo 1: filtr górnoprzepustowy (High Pass), wycina buczenie i dudnienie poniżej wskazanej częstotliwości.**

1. W oknie FX: z listy **Shift+Tab 2 razy** („Remove", „Add"), **Enter**, wpisujemy **reaeq**, **Strzałka w dół** (NVDA „List1, lista, ReaEQ (Cockos) …, 1 z 1"), **Enter**.
2. Naciskaj **Tab, aż usłyszysz** „Type:, lista rozwijana, Low Shelf, zwinięte" (po drodze mijasz pole komentarza, presety i kilka innych kontrolek wtyczki — pomijamy je). Naciśnij **Strzałkę w dół 4 razy**, NVDA kończy na „High Pass".
3. Naciskaj **Tab dalej, aż usłyszysz** „Frequency (Hz), pole edycji, zaznaczone 100.0". Wpisz: **mężczyzna 80** (sprawdzone **90**), **kobieta 100**, **Enter**.

**Pasmo 2: obniżenie „zmulenia" głosu.** Wartości 250 Hz, −3 dB, BW 1.00 zostały sprawdzone (odczytane z powrotem).

1. Od pola „Frequency (Hz)" pasma 1 (gdzie skończyłeś wyżej) naciskaj **Tab, aż usłyszysz** „Bands, dialog z zakładkami", „1, zakładka, zaznaczony" (po drodze mijasz Gain, Bandwidth i kilka checkboxów — pomijamy je). Naciśnij **Strzałkę w prawo**: NVDA przechodzi na zakładkę 2.
2. Naciskaj **Shift+Tab, aż usłyszysz** „Type:, lista rozwijana, Band" — to pierwsza kontrolka pasma. Dla pasma 2 typ „Band" jest już domyślny, nic nie zmieniamy.
3. Naciskaj **Tab, aż usłyszysz** „Frequency (Hz), pole edycji, zaznaczone 300.0". Wpisz **mężczyzna 250**, **kobieta 300**, **Enter**.
4. Naciskaj **Tab dalej, aż usłyszysz** „Gain (dB), pole edycji, zaznaczone 0.0". Wpisz **mężczyzna -3**, **kobieta -2**, **Enter**.
5. Naciskaj **Tab dalej, aż usłyszysz** „Bandwidth (oct), pole edycji, zaznaczone 2.00". Wpisz **1.00**, **Enter**.

**Pasmo 3: obecność i czytelność (to pasmo podbijamy, żeby słowa były wyraźniejsze).** Sprawdzone: 3500 Hz, +2 dB, BW 1.00.

1. Od pola „Bandwidth (oct)" pasma 2 naciskaj **Tab, aż usłyszysz** „Bands, dialog z zakładkami". Naciśnij **Strzałkę w prawo**: zakładka 3.
2. Naciskaj **Shift+Tab, aż usłyszysz** „Type:, lista rozwijana, Band" (dla pasma 3 typ „Band" też zostaje domyślny). Potem **Tab, aż usłyszysz** „Frequency (Hz), pole edycji". Wpisz **mężczyzna 3500**, **kobieta 4000**, **Enter**.
3. **Tab, aż usłyszysz** „Gain (dB), pole edycji". Wpisz **2** (obie płcie), **Enter**.
4. **Tab, aż usłyszysz** „Bandwidth (oct), pole edycji". Wpisz **1.00**, **Enter**.

Wartości dla głosu żeńskiego (100 Hz, 300 Hz −2 dB, 4000 Hz) są **zalecane**; mechanizm wpisywania jest sprawdzony, same liczby nie były weryfikowane słuchem.

### 4.5 ReaComp (kompresor)

ReaComp to kompresor: zmniejsza różnicę między cichymi a głośnymi fragmentami mowy, więc podcast brzmi równiej i nie trzeba ciągle kręcić głośnością. Główne pokrętła: **Threshold** (próg, powyżej którego kompresor zaczyna działać), **Attack** (jak szybko zaczyna działać), **Release** (jak szybko puszcza), **Ratio** (jak mocno ściska; 3:1 to umiarkowanie).

1. W oknie FX: z listy **Shift+Tab 2 razy** („Remove", „Add"), **Enter**, wpisujemy **reacomp**, **Strzałka w dół** (NVDA „List1, lista, ReaComp (Cockos), 1 z 1"), **Enter**. NVDA: „VST: ReaComp (Cockos), 3 z 3".
2. Naciskaj **Tab, aż usłyszysz** „Threshold (dB), pole edycji, zaznaczone +0.0" (przy nim NVDA mówi jeszcze „ReaComp, grupa"; po drodze mijasz pole komentarza, presety i kilka innych kontrolek wtyczki — pomijamy je). Wpisz **-18**, **Enter**.
3. Naciskaj **Tab dalej, aż usłyszysz** „Attack (ms), pole edycji, zaznaczone 3.0" (po drodze: Pre-comp, przy nim NVDA mówi jeszcze „Envelope, grupa" — pomijamy). Wpisz **10**, **Enter**.
4. Naciskaj **Tab dalej, aż usłyszysz** „Release (ms), pole edycji, zaznaczone 100". Wpisz **150**, **Enter**.
5. Naciskaj **Tab dalej, aż usłyszysz** „Ratio (:1), pole edycji, zaznaczone 4.00" (po drodze: Auto release — pomijamy). Wpisz **3** (stosunek 3:1), **Enter**.
6. Te wartości są sprawdzone wpisywaniem i odczytem. Dla obu płci takie same. Przy bardzo dynamicznym głosie (krzyki/szepty) obniż próg do −22.
7. Kontrola odczytem: Shift+Tab po kolei, NVDA: „Ratio (:1), suwak, 3", „Release (ms) … 150", „Attack (ms) … 10", „Threshold (dB) … -18".

### 4.6 Łańcuchy efektów (FX chains): kopiowanie, zapisywanie, wczytywanie

Łańcuch efektów (FX chain) to cały zestaw wtyczek ze ścieżki — np. ReaFir + ReaGate + ReaEQ + ReaComp razem z ich ustawieniami — zapisany jako jedna całość. Dzięki temu nie trzeba za każdym razem dodawać i ustawiać czterech wtyczek z osobna: albo kopiujesz gotowy łańcuch na inną ścieżkę w tym samym projekcie, albo zapisujesz go raz na dysk i wczytujesz w dowolnym innym projekcie.

**Szybkie skopiowanie łańcucha na inną ścieżkę (bez zapisywania pliku):**

1. Zaznacz ścieżkę ze skończonym łańcuchem (np. Mowa) i otwórz jej okno FX (**F**). Fokus stoi na liście wtyczek.
2. **Ctrl+A**: zaznacza wszystkie wtyczki na liście (NVDA: „wszystko zaznaczone" albo podobny komunikat).
3. **Ctrl+C**: kopiuje zaznaczone wtyczki do schowka (NVDA: „skopiowano" / „copied").
4. Zaznacz ścieżkę docelową, otwórz jej okno FX (**F**). Jeśli ścieżka nie ma jeszcze żadnych wtyczek, REAPER od razu otworzy też okno „Add FX" na wierzchu — **uwaga: Escape (albo Cancel) zamyka wtedy całe okno FX razem z nim, nie tylko „Add FX"**. Żeby zostać w pustym, ale otwartym oknie FX, najprościej dodać w ten sposób dowolną wtyczkę (wpisz jej nazwę w polu wyszukiwania, Enter), a zaraz potem zaznaczyć ją na liście i usunąć klawiszem **Delete** — okno FX zostaje otwarte i puste. Fokus zostaje na (teraz pustej) liście wtyczek.
5. **Ctrl+V**: wkleja cały skopiowany łańcuch razem z ustawieniami. NVDA potwierdza dodanie wtyczek, tak samo jak przy zwykłym dodawaniu. **Cała ta sekwencja została sprawdzona na żywo w REAPERZE.**

**Zapisanie łańcucha na stałe (do użycia w innych projektach):**

1. W oknie FX zaznacz wtyczki do zapisania: **Ctrl+A** (cały łańcuch) albo wybierz pojedyncze pozycje strzałkami z wciśniętym Ctrl/Shift, tak jak w zwykłej liście.
2. **Ctrl+S**: otwiera okno zapisu łańcucha („Save FX chain as…" albo podobne). Wpisz nazwę (np. `Mowa-podcast`), zatwierdź zapis — REAPER zapamiętuje plik `.RfxChain` w swoim folderze z łańcuchami.

**Wczytanie zapisanego łańcucha:**

- Najprościej: w oknie „Add FX" (ten sam ekran, co przy dodawaniu pojedynczej wtyczki — rozdział 4.1) wpisz w polu wyszukiwania nazwę zapisanego łańcucha. Zwykle pojawia się na liście wyników obok zwykłych wtyczek — wybierz go tak samo (Strzałka w dół, Enter).
- Jeśli go tam nie znajdziesz: na liście wtyczek w oknie FX otwórz menu kontekstowe klawiszem **Apps** (albo Shift+F10), wejdź w podmenu **„FX chains"**, a w nim wybierz **„Load FX chain..."** (skrót: Shift+Insert) — otworzy się okno wyboru pliku, w którym wskazujesz zapisany `.RfxChain`. W tym samym podmenu „FX chains" znajdziesz też „Save selected FX as chain..." i „Save all FX as chain..." — alternatywę dla zwykłego Ctrl+S z punktu wyżej. **Potwierdzone w praktyce: menu jest zagnieżdżone, nie jako pozycja bezpośrednio na pierwszym poziomie.**

**Usunięcie pojedynczej wtyczki z łańcucha:** zaznacz ją na liście w oknie FX i naciśnij **Delete** (ta sama lista, ten sam klawisz, co przy innych elementach w REAPERZE).

**Tymczasowe wyłączenie wtyczki bez usuwania jej z łańcucha:** w oknie samej wtyczki odznacz checkbox **„FX Active"** (Tab do niego tak jak w krokach powyżej, Shift+Spacja przełącza) — dźwięk przechodzi przez nią bez przetwarzania, a ustawienia zostają zapamiętane na wypadek, gdybyś chciał ją z powrotem włączyć.

## 5. Etap 5: ścieżka z muzyką, ustawienie mowy względem muzyki i autoduck (sidechain)

Autoduck (inaczej sidechain) to automatyczne przyciszanie muzyki, gdy ktoś mówi: kompresor na ścieżce muzyki „podsłuchuje" ścieżkę mowy i gdy mowa gra, obniża muzykę, a gdy milknie, muzyka wraca.

Założenie: **routing ustawiasz na ścieżce MUZYKI (receive od mowy)**. Routing to sposób połączenia ścieżek; „receive" znaczy, że muzyka odbiera dźwięk z mowy. Mowa jest źródłem sygnału sterującego (detektora), muzyka jest przyciszana.

### 5.1 Nowa ścieżka i muzyka

1. **Ctrl+Home**, **Ctrl+T**, wpisz **Muzyka**, **Enter** (NVDA: „2 " … „Track name"; potem „okno").
2. **Ctrl+Home** (kursor 0). **Ctrl+I**: okno „Import file into project:", pole „Nazwa pliku". **Ctrl+A**, wpisz pełną ścieżkę (np. `C:\muzyka\utwor.wav`), **Enter**. Muzyka ląduje na zaznaczonej ścieżce od kursora. **Po imporcie kursor stoi na końcu muzyki** (NVDA: „1 min 15.000 sec"), więc wróć **Ctrl+Home**.
3. Kontrola: Ctrl+Prawo → „1 muzyka.wav 0.000 sec", Ctrl+Shift+Space → „2.1 muzyka.wav".

**Wariant: wklejenie pliku ze schowka (Ctrl+V).** Jeśli masz plik audio skopiowany w Eksploratorze Windows (Ctrl+C na pliku), możesz go wkleić na ścieżkę bez przechodzenia przez okno importu: zaznacz ścieżkę docelową, ustaw kursor w miejscu, gdzie ma się zacząć (**Ctrl+Home** albo **Ctrl+J**), i naciśnij **Ctrl+V** w oknie głównym REAPERA (nie w Eksploratorze). Plik ląduje na ścieżce dokładnie tak samo, jak przy imporcie — to po prostu krótsza droga, gdy plik masz akurat skopiowany. Ta sama sztuczka działa też do szybkiego powielenia itemu w obrębie projektu: zaznacz istniejący item, **Ctrl+C**, ustaw kursor w nowym miejscu (na tej samej albo innej ścieżce), **Ctrl+V**.

### 5.2 Ustawienie początku mowy względem muzyki

Chcesz np. 10 s muzyki, a potem mowa (albo 30 s: wpisz `0:30`):

1. Ustaw tryb **ripple off** (Alt+Shift+P, Ctrl+Shift+P kontroluje).
2. Zaznacz ścieżkę mowy (**Góra**: „1 Mowa 2 items"), **Ctrl+Prawo** do itemu, który ma być początkiem mowy. Jeśli ciszy już nie potrzebujesz: zaznacz item ciszy i **Delete**. Zaznacz pierwszy item z mową, sprawdź **Ctrl+Shift+Space** („1.2 mowa.wav").
3. **Ctrl+J**, wpisz `10`, **Enter** (NVDA: „0 min 10.000 sec").
4. **Ctrl+Alt+Shift+,** (przecinek) — „Move position of item to edit cursor" (NVDA: „… start 0 min 10.000 sec, end 0 min 29.161 sec"). Początek zaznaczonego itemu staje na kursorze.
5. Gdy mowa składa się z wielu itemów: **Ctrl+A** zaznacza **wszystkie itemy w projekcie** (NVDA: „2 items selected", a **Ctrl+Shift+Space** wymienia je: „1.1 mowa.wav, 1.2 mowa.wav"). Zrób to **zanim wstawisz muzykę**, bo Ctrl+A obejmuje też itemy innych ścieżek. Potem **Ctrl+J**, czas, **Ctrl+Alt+Shift+,**: wszystkie zaznaczone itemy przesuwają się razem, a odstępy między nimi zostają. Sprawdzone: pierwszy item stanął na 3 s, drugi, który był 5,1 s dalej, na 8,1 s.

### 5.3 Routing sidechain na ścieżce muzyki

1. Zaznacz ścieżkę **Muzyka** (Dół: „2 Muzyka 1 item").
2. **I** (Twój skrót „Track: View routing and I/O for current/last touched track"). Otwiera się okno „Routing for track 2: Muzyka". NVDA: „strona … dB Pan Width".
3. Po otwarciu okna naciskaj **Tab, aż usłyszysz** **„Track channels:, lista rozwijana, 2"**. Naciśnij **Strzałkę w dół jeden raz** → **„4"**. (Muzyka przyjmie teraz 4 kanały: 1-2 muzyka, 3-4 sygnał sterujący z mowy.)
4. Naciskaj **Tab dalej, aż usłyszysz** „- Receives -" („Add new receive..."), czyli nasz cel (po drodze mijasz suwaki głośności/panoramy/szerokości ścieżki, Sends i kilka innych kontrolek — pomijamy je).
6. Na liście „Receives": **Strzałka w dół 1×** → „Add receive from new track", **Strzałka w dół 2×** → **„1: Mowa"**. **Wybór od razu dodaje receive** (nie trzeba nic klikać ani zatwierdzać).
7. **Tab** → NVDA: **„Receive from track 1 "Mowa": Delete, przycisk"**. Dalej Taby: „Send Volume Value", „Send Pan Value" (poziom i panorama wysyłki).
8. **Kanały wysyłki ustawiasz w menu kontekstowym na przycisku „Delete":** fokus na przycisku „Delete" (Tab z „Receives"), klawisz **Menu / Apps** (lub Shift+F10). NVDA: „Kontekst, menu". Pozycje (Strzałka w dół): „MIDI volume/pan", „Envelopes and automation", „Mute", „Phase/polarity", „Mono", **„Destination audio channel 1/2"**, „Source MIDI channel All", „Destination MIDI channel All", „Source audio channel 1/2", „Send type Post-Fader (Post-Pan)".
9. Na **„Destination audio channel 1/2"** naciśnij **Enter** (Strzałka w prawo nie otwiera podmenu). Podmenu: „1/2" (zaznaczone), „2/3", **„3/4"**, „1", „2", „3", „4", „(New channels on receiving track)". **Strzałka w dół do „3/4", Enter.** Okno wraca, kontrola: Apps ponownie, Strzałka w dół do przedostatniej okolicy: „Destination audio channel 3/4". Zamknij menu (Esc).
10. Zamknij okno routingu: **Esc**.

### 5.4 ReaComp na ścieżce Muzyka (autoduck)

1. Ścieżka Muzyka zaznaczona, **F**, wpisz **reacomp**, Strzałka w dół, **Enter**.
2. Naciskaj **Tab, aż usłyszysz** „Threshold (dB), pole edycji, zaznaczone +0.0" (po drodze mijasz pole komentarza, presety i kilka innych kontrolek wtyczki — pomijamy je). Wpisz **-35**, **Enter**. (Próg niżej niż na mowie, bo to mowa ma uruchamiać przyciszanie.)
3. Naciskaj **Tab dalej, aż usłyszysz** „Attack (ms), pole edycji" (po drodze: Pre-comp — pomijamy). Wpisz **20** (ms, jak szybko muzyka się przycisza), **Enter**.
4. Naciskaj **Tab dalej, aż usłyszysz** „Release (ms), pole edycji". Wpisz **500** (ms, jak szybko muzyka wraca do głośności po mowie), **Enter**.
5. Naciskaj **Tab dalej, aż usłyszysz** „Ratio (:1), pole edycji" (po drodze: Auto release — pomijamy). Wpisz **6** (jak mocno przycisza), **Enter**.
6. Naciskaj **Tab dalej, aż usłyszysz** **„Detector input:, lista rozwijana, Main Inputs"** (po drodze: Knee — pomijamy). („Detector input" to sygnał, według którego kompresor decyduje, kiedy przyciszać.) Naciśnij **Strzałkę w dół jeden raz** → **„Auxiliary Inputs"** (wejścia 3-4, czyli mowa z receive). Kolejne pozycje to „Main Input Channel L/R" i inne; **nie** wybieraj ich.
9. Efekt: gdy mowa gra, muzyka jest przyciszana, po mowie wraca w pół sekundy. **Zmierzyłem to na wyrenderowanym pliku:** muzyka sama miała ok. −17,7 dB, w trakcie mowy poziom całości spadał do ok. −19…−23 dB, a po końcu mowy muzyka wracała do −17,9 dB (okna po 2 s).
10. Możesz tu dostroić: głębsze przyciszanie → niższy próg (np. −40) lub wyższy ratio (np. 8); wolniejszy powrót → release 800.

## 6. Etap 6: fade in i fade out

Fade to stopniowe narastanie głośności na początku (fade in) albo stopniowe wyciszanie na końcu (fade out), dzięki któremu muzyka nie wchodzi ani nie urywa się nagle. Fade'y robisz na itemie **muzyki** (zaznacz go: Dół na ścieżkę Muzyka, Ctrl+Prawo, Ctrl+Shift+Space → „2.1 muzyka.wav").

- **Fade in:** ustaw kursor w miejscu końca narastania (**Ctrl+J**, np. `0:03`), **Ctrl+Alt+I**. NVDA: **„1 item faded in to cursor"**. Fade trwa od początku itemu do kursora.
- **Fade out:** ustaw kursor w miejscu początku wyciszania (**Ctrl+J**, np. `1:10`), **Ctrl+Alt+O**. NVDA: **„1 item faded out from cursor"**. Fade trwa od kursora do końca itemu.

Sprawdziłem na wyrenderowanym pliku: początek muzyki cichy i narastający do ok. 3 s, końcówka opada (−18,3 → −21,5 → −34 dB w ostatnich oknach).

## 7. Muzyka na całą długość podcastu, bez słyszalnych cięć

Gdy podcast jest dłuższy niż muzyka, **nie kopiuj ręcznie** itemu. Wykorzystaj zapętlenie źródła (item powtarza swoją zawartość w kółko, gdy go wydłużysz) i wydłuż item do końca podcastu.

1. **Zaznacz item muzyki** (Dół na ścieżkę Muzyka, Ctrl+Prawo, Ctrl+Shift+Space).
2. Włącz **zapętlenie źródła**: **F4** (lista akcji), wpisz **loop source**, **Shift+Tab 5 razy** do listy (NVDA: „List1, lista"), Strzałka w dół: pierwsza pozycja **„Item properties: Loop item source"**, **Enter**. NVDA mówi **„enabled loop source"** albo **„disabled loop source"**. **To przełącznik**, więc sprawdź komunikat: ma być „enabled". Jeśli „disabled", uruchom akcję jeszcze raz. (W moim projekcie muzyka po imporcie miała już zapętlenie włączone.)
3. Znajdź koniec podcastu: zaznacz **ostatni item mowy** (Ctrl+Prawo kilka razy do końca), **Ctrl+Shift+.** (kursor na koniec itemu mowy). Możesz dodać 5 do 10 s na outro: **Ctrl+J**, `+5`, Enter.
4. Zaznacz item muzyki ponownie (Dół/Góra na ścieżkę, Ctrl+Prawo, kontrola Ctrl+Shift+Space) i **Shift+Win+.** (Twoja akcja „Item: Trim right edge of item to edit cursor", czyli przytnij prawą krawędź itemu do kursora). NVDA: **„Trim right edge of item to edit cursor 3 min 0.000 sec"**. Item muzyki ma teraz długość podcastu i **powtarza się sam** w pętli.
5. **Fade out** (rozdział 6) na końcu itemu: kursor 5 do 10 s przed końcem, Ctrl+Alt+O.
6. Sprawdziłem: po przycięciu itemu 75 s muzyki do 3:00 render dał plik MP3 o długości 3:00 (2,88 MB przy 128 kbps).

**Ważne: zapętlenie w REAPERZE jest twarde** (bez automatycznego crossfade na łączeniu). Brak słyszalnych cięć uzyskasz, jeśli:

- **Muzyka jest zrobiona jako loop** (długość równa pełnym taktom, koniec płynnie przechodzi w początek). Utwory „loopable" z bibliotek royalty-free tak działają. To najprostszy sposób.
- **Albo** zrobisz łączenie z nakładką i crossfade (płynnym przejściem, w którym koniec jednego kawałka cichnie, a początek drugiego narasta). Sprawdzone kroki:
  1. Włącz auto-crossfade **przed** edycją: **Alt+Shift+X** przełącza, NVDA mówi „crossfade on" albo „crossfade off". Ma być „crossfade on". Crossfade jest naliczany przy edycji itemów (wklejeniu, przesunięciu), więc ustaw go przed krokiem 3.
  2. Zaznacz item muzyki (Ctrl+Shift+Space: „2.1 muzyka.wav") i **Ctrl+C**. NVDA: „1 item copied". Jeśli usłyszysz „1 track copied", nie był zaznaczony żaden item (skopiowała się ścieżka), więc cofnij i zaznacz item.
  3. **Ctrl+J**, czas początku nakładki (np. dla 75-sekundowej muzyki i 3 s nakładki: `1:12`), Enter, ścieżka z muzyką zaznaczona, **Ctrl+V**. NVDA: „1 item added". Kopia zaczyna się na kursorze i nachodzi na koniec pierwszego itemu. Nakładkę możesz skorygować: zaznacz drugi item (Ctrl+Prawo/Ctrl+Lewo, kontrola Ctrl+Shift+Space: „2.2 muzyka.wav"), **Ctrl+J**, nowy czas, **Ctrl+Alt+Shift+,**.
  4. W miejscu nakładki REAPER sam miksuje oba itemy z płynnym przejściem. Pomiar na wyrenderowanym pliku (5 s nakładki): poziom zmienia się łagodnym łukiem o ok. 1,8 dB i wraca, bez skoku. Przy wyłączonym crossfade poziom w tym miejscu miał inny przebieg (w moim teście spadał o ok. 1,7 dB do płaskiego odcinka). Krótko: wynik zależy od tego przełącznika, więc ustaw go przed edycją. Po wykonaniu zawsze odsłuchaj łączenie (kursor kilka sekund przed nakładką, Spacja).

Moja rekomendacja: wybieraj muzykę zrobioną do zapętlania, a pętlę i przycięcie robisz akcjami z powyższych kroków. Do odsłuchu łączenia ustaw kursor kilka sekund przed końcem pierwszego obiegu (np. **Ctrl+J** na `1:12` dla 75-sekundowej muzyki) i odtwórz Spacją.

## 8. Etap 7: eksport do MP3

Eksport (render) to zapisanie całego podcastu, czyli zmiksowania wszystkich ścieżek, do jednego pliku audio.

1. **Ctrl+Home** (pewność, że nic nie jest zaznaczone jako zakres czasu). Możesz sprawdzić Ctrl+Shift+Space („no time selection"). Render domyślnie ma zakres „Entire project".
2. **Ctrl+Alt+R**: okno „Render to File". Fokus w polu **„Render output file name, pole edycji, zaznaczone $project"**. Wpisz nazwę pliku bez rozszerzenia (np. **odcinek01**), zastępuje zaznaczone `$project`. Katalog domyślny: `C:\Users\<użytkownik>\OneDrive\Documents\REAPER Media` (NVDA czyta pełną ścieżkę w polu „Final render output file name"). **Uwaga:** przy pierwszym otwarciu okna w projekcie fokus jest w polu nazwy; przy kolejnych okno pamięta ostatnio używaną kontrolkę (np. „Render 1 file" albo „Render source"). Jeśli NVDA nie czyta pola „Render output file name", dojdź do niego Tabem lub Shift+Tabem, zanim zaczniesz pisać.
3. Naciskaj **Tab, aż usłyszysz** „Format:, lista rozwijana, WAV" (po drodze mijasz kilkanaście kontrolek: nazwę pliku z wildcardami, sample rate, liczbę kanałów, kilka checkboxów — niczego tam nie zmieniamy).
4. Na liście „Format:" naciśnij **Strzałkę w dół 4 razy**: AIFF, CAF, FLAC, **„MP3 (encoder by LAME project)"**.
5. **Tab** → „Mode: Constant bitrate (CBR)" (zostaw — stała liczba kilobitów na sekundę), **Tab** → bitrate: wpisz **128 kbps** (dla mowy wystarcza; dla muzyki stosuje się zwykle 192 kbps, wyższy bitrate to lepsza jakość i większy plik), **Tab** → jakość „q=2 (default)" (zostaw).
6. Naciskaj **Tab dalej, aż usłyszysz** **„Render 1 file, przycisk"** (po drodze mijasz kilkanaście checkboxów typu joint stereo, ReplayGain, „Silently increment filenames…" itd. — niczego tam nie zmieniamy).
7. **Enter.** NVDA: **„Rendering to file…, dialog, MP3 (lame_enc) 44100Hz 2ch 128kbps CBR q=2"**, a po chwili **„Finished in 0:02 (61x realtime)"**.
10. Jeśli plik o tej nazwie już istnieje, pojawia się **„Render Warning: File already exists"**. Przyciski (Shift+Tab od „Cancel"): „Overwrite files" (fokus domyślny), „Increment filenames". **Enter na „Overwrite files" nadpisuje**, „Increment filenames" dopisuje numer (np. `podcast_test-001.mp3`). Wybór sprawdzony: wybrałem „Increment filenames".
11. Zamknij okno renderu **Esc**.
12. **Normalizacja do -16 LUFS i limit -1 dB w samym renderze (sprawdzone).** Brickwall limit to ogranicznik, który nie pozwala szczytom dźwięku przekroczyć zadanego poziomu (żeby nie przesterowało). Normalizacja ustawia głośność całego odcinka na standard podcastowy −16 LUFS.
    1. W oknie renderu Tab do przycisku **„Postprocess..."** (po włączeniu i ustawieniu nazywa się „Normalize/Limit"). Nie ma stałej liczby Tabów, bo okno zapamiętuje, na której kontrolce skończyłeś. Szukaj po komunikacie NVDA.
    2. **Enter**: okno „Postprocess Render". Pierwsza kontrolka: **„Normalize:, pole wyboru"**. **Spacja** zaznacza (NVDA: „oznaczone").
    3. **Tab**: lista typu („LUFS-I", zostaw). **Tab**: **„Normalization target, pole edycji, zaznaczone -24.00"**, wpisz **-16**. Kolejne Taby: „too loud", „too quiet" (zostaw), lista „Normalize each file separately" (zostaw).
    4. **Tab**: **„Brickwall limit:, pole wyboru"**, **Spacja** („oznaczone"). **Tab**: lista „Peak" (zostaw). **Tab**: **„Brickwall limit, pole edycji, zaznaczone +0.00"**, wpisz **-1**.
    5. Okno nie ma przycisku OK. **Esc** zamyka je i zapisuje ustawienia. W oknie renderu pole „Postprocessing enabled" jest wtedy automatycznie zaznaczone.
    6. Renderuj normalnie. **Wynik pomiaru wyrenderowanego pliku: zintegrowana głośność −16,0 LUFS, szczyt true peak −2,3 dBFS** (czyli poniżej limitu −1 dB).
    7. Normalizacja itemów z rozdziału 4.0 pozostaje potrzebna do wyrównania poziomu mowy przed miksem; ta z renderu ustawia poziom całego odcinka.

## 9. Markery: oznaczanie miejsc w nagraniu

Marker to „pinezka" wstawiona w konkretnym miejscu na osi czasu, z własną nazwą — nie wpływa na dźwięk, służy tylko do szybkiego poruszania się po projekcie i zapamiętywania miejsc, do których chcesz wrócić: np. koniec intra, miejsce, gdzie ma wejść muzyka, fragment do ponownego przesłuchania, albo granice rozdziałów w dłuższym odcinku.

1. **Dodanie markera:** ustaw kursor w miejscu, które chcesz oznaczyć (**Ctrl+J**, czas, Enter — albo zwykłym poruszaniem się po osi, rozdział 3.5), i naciśnij **M**. Marker powstaje natychmiast, bez żadnego okna, z kolejnym numerem (1, 2, 3...) jako tymczasową nazwą — **Potwierdzone w praktyce.**
2. **Nawigacja do konkretnego markera:** klawisze **1–0** w górnym rzędzie klawiatury (nie na klawiaturze numerycznej) przenoszą kursor od razu do markera o tym numerze (1 do 10) — **Potwierdzone w praktyce.**
3. **Nawigacja do poprzedniego/następnego markera:** w samym REAPERZE (bez dodatków typu OSARA) nie ma domyślnego skrótu klawiszowego na to — trzeba go sobie przypisać w Action List (szukaj akcji „Markers: Go to previous marker/region" i „...next marker/region") albo klikać strzałki obok pola czasu w transporcie. Jeśli korzystasz z OSARA, może ona mieć własny, inny domyślny skrót — sprawdź u siebie w Action List.
4. **Edycja nazwy markera:** przejdź do niego (punkt 2) tak, żeby kursor stanął dokładnie na markerze, i naciśnij **Shift+M** — otwiera się okno „Edit Marker" z polem nazwy (i dodatkowo ID, Lane, pozycja, kolor); popraw tekst, **Enter** zatwierdza, **Escape** anuluje — **Potwierdzone w praktyce.**
5. **Usunięcie markera:** przejdź do niego klawiszem numerycznym (1–0), tak żeby kursor dokładnie na nim stanął, i naciśnij **Delete**. (Delete w REAPERZE działa zależnie od kontekstu: usuwa item, ścieżkę, zaznaczenie czasu albo marker — tu, stojąc dokładnie na markerze bez zaznaczonego itemu, usunie marker.) — **Potwierdzone w praktyce.**

Markery nie mają wpływu na eksportowany plik — to wyłącznie pomoc nawigacyjna w samym REAPERZE, więc możesz ich używać swobodnie, bez obawy, że coś zepsują w gotowym nagraniu.

## 10. Ściąga: cały podcast w skrócie

1. Ctrl+Home, Ctrl+T, „Mowa", Enter. F7, F8 F8. R. **Najpierw 3 do 5 s ciszy**, potem mowa. Spacja, Enter.
2. Ctrl+Prawo, Tab (pierwsze słowo), S: cisza jako osobny item. Cięcie dalej: Tab, S (gdy S mówi „0 items added": A). Ripple: Alt+Shift+P.
3. Normalizacja: Ctrl+Home, Ctrl+A (cisza i mowa razem), Ctrl+Shift+N, Tab, −18, Tab, Tab, Dół 2× („Normalize as if one long item"), Tab, Enter.
4. Odszumianie: stań na itemie ciszy, pętla ciszy: `[`, Ctrl+Shift+., `]`, Ctrl+R. F → reafir → Strzałka w dół → Enter. Mode: Subtract (4× w dół), Tab 22, Shift+Spacja, Spacja (5 do 10 s), Spacja, Shift+Spacja, Esc, Ctrl+R (pętla wyłączona).
5. ReaGate (Tab 10: −50, Tab 16: 100, Tab 18: 250). ReaEQ (HP 80/100 Hz; pasmo 2 250 Hz −3 dB / 300 Hz −2 dB; pasmo 3 3500/4000 Hz +2 dB). ReaComp (−18, 10, 150, 3).
6. Nowa ścieżka „Muzyka", Ctrl+I. Mowa na 10 s: Ctrl+J `10`, Ctrl+Alt+Shift+,.
7. Na Muzyce: I, Track channels 4 (Tab aż „Track channels", Dół), Receives (Tab dalej aż „Receives"), Dół Dół („1: Mowa"), Tab (Delete), Apps → Destination audio channel → 3/4. F → reacomp → Tab aż „Detector input" → Dół („Auxiliary Inputs") → −35, 20, 500, 6.
8. Fade: Ctrl+J, Ctrl+Alt+I; Ctrl+J, Ctrl+Alt+O.
9. Długi podcast: F4 „loop source" (enabled), kursor na koniec mowy, Shift+Win+. na itemie muzyki.
10. Ctrl+Alt+R, nazwa, Format → MP3, Render 1 file, Enter.
11. FX chain na inną ścieżkę: w oknie FX Ctrl+A, Ctrl+C, na nowej ścieżce F, dodaj dowolną wtyczkę i od razu Delete (puste okno FX), Ctrl+V. Zapis na stałe: Ctrl+S w oknie FX. Wczytanie: Apps → FX chains → Load FX chain.
12. Marker: M (dodaj natychmiast), Shift+M stojąc na markerze (edytuj nazwę, Enter), 1–0 (skok do markera 1–10), Delete stojąc na markerze (usuń).

## 11. Montaż wideo: plansze, logo, napisy i eksport do MP4

Ten rozdział dochodzi, gdy do podcastu (nagranego i obrobionego według rozdziałów 1–8) chcesz dołożyć warstwę wideo: planszę tytułową z tekstem, logo w rogu obrazu i finalny eksport do pliku MP4 zamiast samego MP3. REAPER traktuje wideo jak kolejny rodzaj itemu na ścieżce — te same zasady z rozdziału 0 (Tab po kolei, wartości liczbowe przez pole edycji + Enter, Ctrl+Shift+Space do sprawdzenia zaznaczenia) obowiązują identycznie. Dochodzi jedna nowa wtyczka wbudowana w REAPERA: **Video Processor** — to ona rysuje napisy, nakłada obrazki i robi większość efektów wizualnych, sterowana krótkim skryptem (EEL2) i/lub gotowymi presetami.

**Całość sprawdzona na żywo z włączoną NVDA** (REAPER 7.84, OSARA), łącznie z dokładnym brzmieniem komunikatów. W kilku miejscach draft roboczy (z wcześniejszych testów bez czytnika ekranu) okazał się nieścisły — poprawki są oznaczone wprost.

### 11.0 Instalacja: FFmpeg (wymagany do importu i eksportu wideo)

Sam REAPER potrafi wyświetlać i ciąć wideo bez dodatków, ale **do importu większości formatów wideo (MP4 itp.) i do eksportu do MP4 potrzebuje bibliotek FFmpeg/libav** — to osobne pliki DLL, nie wystarczy mieć zainstalowany sam program `ffmpeg.exe` z linii poleceń. **Potwierdzone w praktyce: bez tych DLL-i w liście formatów renderu w ogóle nie ma pozycji „FFmpeg/libav encoder", a import pliku wideo może się nie udać.**

1. Zainstaluj pakiet **„FFmpeg (Shared)"** — w PowerShell: `winget install Gyan.FFmpeg.Shared`. **Uwaga:** zwykły pakiet „FFmpeg" (bez dopisku „Shared", tzw. `full_build` statyczny) **nie zawiera** osobnych plików DLL i REAPER go nie wykorzysta — szukaj dokładnie wariantu „Shared".
2. Po instalacji odszukaj folder z plikami `bin` tego pakietu (zwykle w `...\WinGet\Packages\Gyan.FFmpeg.Shared_...\ffmpeg-...-full_build-shared\bin\`) i skopiuj z niego siedem plików: `avcodec-*.dll`, `avdevice-*.dll`, `avfilter-*.dll`, `avformat-*.dll`, `avutil-*.dll`, `swresample-*.dll`, `swscale-*.dll`.
3. Wklej je do folderu `%APPDATA%\REAPER\UserPlugins` (czyli `C:\Users\<Twoja nazwa>\AppData\Roaming\REAPER\UserPlugins`). **To jest folder zapisywalny bez uprawnień administratora** — kopiowanie tych samych plików do `C:\Program Files\REAPER (x64)\` kończy się błędem „Access denied", jeśli REAPER nie działa na uprawnieniach administratora. `UserPlugins` jest jednym z miejsc, w których REAPER szuka tych bibliotek, więc wystarczy.
4. **Sprawdzenie, że REAPER widzi biblioteki:** Action List (**F4**), wpisz **video processor show decoder**, **Strzałka w dół**, **Enter** — otwiera się okno z informacją o dostępnych dekoderach/enkoderach. Jeśli FFmpeg jest widoczny, okno wylicza długą listę kodeków (H.264, AAC itd.); jeśli nie, lista jest krótka/pusta albo pojawia się komunikat o braku bibliotek. **Potwierdzone w praktyce: po skopiowaniu DLL-i do UserPlugins okno od razu pokazało pełną listę kodeków, bez restartu REAPERA.**
5. Druga, pewniejsza kontrola: otwórz okno renderu (**Ctrl+Alt+R**, patrz 11.7) i sprawdź, czy na liście „Format:" jest pozycja **„FFmpeg/libav encoder (video, compressed audio)"**. Jeśli jej nie ma, biblioteki nie zostały znalezione — sprawdź, czy pliki DLL faktycznie trafiły do `UserPlugins` (nie do podfolderu) i czy są to te z wariantu „Shared".

### 11.1 Ustawienie rozdzielczości wideo projektu

1. **Alt+Enter** (właściwości projektu), w oknie „Project Settings" przejdź do zakładki wideo. **Uwaga, pułapka:** to okno ma zakładki w pasku, po którym poruszasz się **Strzałką w lewo/prawo**, a **nie** Ctrl+Tab czy Ctrl+PageDown — te dwa ostatnie tu nie działają. **I druga pułapka: jeśli fokus stoi na samym pasku zakładek i naciśniesz Enter, zamyka to całe okno (uruchamia domyślny przycisk OK), zamiast zrobić cokolwiek z zakładką.** Po przełączeniu zakładki klawiszem strzałki **nie naciskaj Enter** — przejdź dalej Tabem.
2. Po przejściu na zakładkę „Video" naciśnij **Tab** — pierwsze Taby trafiają na przyciski okna (OK, Cancel, Save as default), **dopiero kolejne** prowadzą do pól samej zakładki: „Frame rate", **„Preferred video size" — pole szerokości, potem pole wysokości**, „Video item visibility". Szukaj po komunikacie NVDA, nie licz Tabów na pamięć — kolejność jest potwierdzona, ale różni się od intuicyjnej (przyciski okna są **przed** polami zakładki).
3. W polu szerokości wpisz np. **1920**, Tab, w polu wysokości **1080**, Enter. (To są wymiary klatki wideo całego projektu — nie każdego pojedynczego klipu).

### 11.2 Import klipu wideo

1. Zaznacz ścieżkę docelową (Góra/Dół), ustaw kursor w miejscu importu (Ctrl+Home albo Ctrl+J).
2. **Ctrl+I** otwiera standardowe okno importu (ten sam typ okna „Eksplorator", co przy imporcie audio w rozdziale 5.1) — w polu nazwy pliku można wpisać **pełną ścieżkę** bezpośrednio, NVDA czyta ją znak po znaku. **Potwierdzone w praktyce.**
3. **Poprawka do wcześniejszego draftu: sam klawisz Insert (bez Ctrl) nie otworzył żadnego okna importu i NVDA nic nie powiedziała — nie polegaj na nim.** Jedyny sprawdzony, działający skrót to **Ctrl+I**.
4. Plik wideo ląduje jako item na ścieżce, dokładnie tak samo jak plik audio — widoczny jest też pasek dźwięku z filmu (jeśli plik ma ścieżkę audio).

### 11.3 Cięcie i przycinanie klipów wideo

Cięcie działa identycznie jak przy audio (rozdział 3): zaznacz item, **Tab/Shift+Tab** do kolejnych „zdarzeń" w materiale (przy wideo to zwykle rzadsze skoki niż przy mowie — orientuj się raczej czasem niż liczbą Tabów), **S** tnie w miejscu kursora. Jedna różnica potwierdzona w praktyce:

- **Poprawka do wcześniejszego draftu: skrót Ctrl+Shift+Spacja na pojedynczym itemie wideo nie zgłosił numeru/nazwy itemu — NVDA powiedziała „no time selection", czyli coś zupełnie innego.** Do przechodzenia między kolejnymi itemami wideo i potwierdzania, który jest aktywny, używaj **Ctrl+Prawo / Ctrl+Lewo** (NVDA czyta numer, nazwę i czas startu itemu, np. „2 klipA.mp4") — to działa tak samo pewnie, jak przy audio.
- **Wydłużenie/skrócenie itemu do konkretnej długości** (np. planszy z domyślnych 10 s na 5 s, albo odwrotnie): zaznacz item, **F2** (Item Properties), **Tab, aż usłyszysz** „Length, pole edycji", wpisz nową długość w sekundach (np. `5` albo `10`), **Enter**. Jeśli chcesz, żeby wydłużony item **powtarzał swoją zawartość** zamiast pokazywać zamrożoną ostatnią klatkę, zaznacz wcześniej w tym samym oknie pole wyboru **„Loop source"**.

### 11.4 Karta tytułowa (plansza) z tekstem — Video Processor

To najbardziej rozbudowana część montażu wideo: pusty, kolorowy „slajd" z napisem, np. tytułem odcinka.

1. **Utworzenie pustego itemu wideo:** zaznacz ścieżkę przeznaczoną na plansze, ustaw kursor w miejscu startu, Action List (**F4**), wpisz **insert dedicated video processor item**, **Strzałka w dół**, **Enter**. Powstaje nowy item (domyślnie 10 sekund) z od razu dodaną wtyczką Video Processor. **Potwierdzone w praktyce.**
2. **Dodanie gotowego presetu napisu:** otwórz okno FX tego itemu (zaznacz item, **Ctrl+F** — „Item: Show FX chain for item take" — albo przez listę akcji tą samą frazą). W oknie FX dojdź do **listy rozwijanej presetów** (domyślnie pokazuje „(Customized processor)" albo nazwę ostatnio używanego presetu).
3. **Ważna poprawka do wcześniejszego draftu: Strzałka w dół na tej liście potrafi się „zaciąć"** — pierwsze naciśnięcie działa (przechodzi na „---- Built-in Presets ----"), ale kolejne naciśnięcia Strzałki w dół (i Page Down) mogą przestać reagować, bez żadnego komunikatu NVDA. **Alt+Dół też nie pomaga — w moim teście ten skrót „wyciekł" do głównego okna REAPERA i o mało nie zmienił głośności innej ścieżki (NVDA: „Track -0.05"), więc go unikaj.**
4. **Sprawdzona, niezawodna metoda wyboru presetu: pisanie pierwszych liter nazwy.** Gdy fokus stoi na liście presetów (otwartej albo zamkniętej), naciśnięcie litery przeskakuje od razu do pierwszego presetu zaczynającego się na tę literę, a kolejne naciśnięcia tej samej litery przechodzą do następnych pasujących pozycji — każdy wybór NVDA czyta natychmiast. Dla presetu „Overlay: Text/Timecode": naciśnij **O** dwa razy (pierwszy raz trafisz na „Overlay: Image overlay", drugi raz na „Overlay: Text/Timecode"). **Potwierdzone w praktyce** — to szybsza i pewniejsza metoda niż strzałki, polecana zamiast nich przy wyborze dowolnego presetu Video Processora.
5. **Jedna dodatkowa pułapka przy świeżo dodanej wtyczce:** zaraz po dodaniu Video Processora (stan „Customized processor", zanim wybierzesz jakikolwiek preset) lista presetów potrafi **nie pojawiać się w ogóle w kolejności Tab/Shift+Tab** — Tab z listy wtyczek skacze od razu do pola edycji kodu, z pominięciem listy presetów. W takiej sytuacji listy nie da się na starcie znaleźć samym Tabem. **Obejście:** poproś o jedno kliknięcie myszą gdziekolwiek w polu listy presetów (sighted assistance na ten jeden klik) — od tej chwili lista wchodzi do kolejności Tab/Shift+Tab normalnie i dalej działa w pełni z klawiatury (łącznie z metodą „pisanie litery" z punktu 4).
6. **Treść napisu** jest ustawiana w linijce `#text="";` na górze skryptu w polu edycji kodu. Dojdź do niego: z listy presetów **Tab, aż usłyszysz** „Video processor editable code area, pole edycji, wielowierszowe". **Ctrl+Home** (początek kodu), **Strzałka w dół** raz (linia z `#text=""`), **Home**. Zaznacz linię **Shift+End**, wpisz nową treść np. `#text="Tytuł odcinka 12";` i zatwierdź zmianę **Ctrl+Enter** (w polu kodu Video Processora zwykły Enter dodaje nowy wiersz, kod kompiluje się po Ctrl+Enter albo po zejściu z pola). Jeśli wpisywanie znaków specjalnych (`"`, `#`, `;`) na Twoim układzie klawiatury sprawia kłopot, możesz skopiować gotową linijkę ze schowka (**Ctrl+V** w tym samym miejscu) — pole obsługuje normalne wklejanie, łącznie z polskimi znakami.
7. **Parametry presetu** (wysokość tekstu, pozycja X/Y, przezroczystość tła itd.) pojawiają się jako suwaki na liście po lewej stronie okna FX, zaraz po wybraniu presetu — każdy z podpisem („text height", „y position", „x position", „bg pad", „text bright", „text alpha", „bg bright", „bg alpha", „fit bg to text", „ignore input"). Dochodzisz do nich Tabem z listy wtyczek, każdy to zwykły suwak/pole edycji — wpisujesz wartość i Enter, tak samo jak przy wtyczkach dźwiękowych z rozdziału 4.
8. **Nazwa itemu/take'a** (żeby odróżnić kolejne plansze na liście itemów) — **F2** na zaznaczonym itemie, pole nazwy, wpisz tekst (działa też wklejanie przez Ctrl+V dla polskich znaków), Enter.

### 11.5 Logo / obrazek na wideo

1. Zaimportuj obrazek (PNG, JPG) na osobną ścieżkę dokładnie jak w 11.2 (**Ctrl+I**, pełna ścieżka pliku, Enter). Powstaje item ze stałym czasem trwania (domyślnie kilka sekund).
2. Dodaj Video Processor na ten item: zaznacz item, **Ctrl+F** (albo F4 → „item fx chain" → Enter) otwiera „Show FX chain for item take". Jeśli item nie ma jeszcze żadnej wtyczki, od razu pojawia się okno „Add FX to Item" z polem filtra — wpisz **video processor**, **Strzałka w dół**, **Enter**.
3. Wybierz preset **„Overlay: Image overlay"** metodą z 11.4 (litera **O**, raz — to pierwszy wynik na literę O). Preset dokłada parametry: **opacity** (przezroczystość), **zoom**, **X offset**, **Y offset**, **filter**, **alpha channel** — każdy jako suwak/pole edycji osiągalne Tabem. **Potwierdzone w praktyce.**
4. Aby logo było widoczne przez cały czas trwania filmu, wydłuż item tak jak w 11.3 (**F2** → pole „Length" → wpisz docelową długość w sekundach → Enter); dla obrazka nie trzeba włączać „Loop source" (statyczny obraz nie ma czego powtarzać).

### 11.6 Fade in / fade out i przejścia (crossfade) na wideo

Mechanizm fade'ów jest ten sam, co przy audio w rozdziale 6 (Ctrl+Alt+I / Ctrl+Alt+O powinny działać identycznie, bo to ta sama własność itemu). W tej sesji dodatkowo sprawdziłem wprost przez listę akcji — przydatne, gdy wolisz wyszukać konkretną akcję zamiast pamiętać skrót:

- **Fade in do domyślnej długości:** Action List (**F4**), wpisz dokładnie **set fade in length**, **Strzałka w dół**, **Enter**. **Potwierdzone w praktyce** — zwróć uwagę, że krótsze zapytanie samo „fade in" zwraca dziesiątki luźno dopasowanych, niezwiązanych wyników (dopasowanie wyszukiwarki REAPERA jest „rozmyte" i dopasowuje nawet fragmenty słów w zupełnie innych opisach) — warto wpisywać dłuższą, dokładniejszą frazę.
- **Fade out do domyślnej długości:** tak samo, fraza **set fade out length**.
- **Crossfade (płynne przejście) między dwoma sąsiednimi klipami wideo wymaga rozszerzenia SWS/S&M** (jeśli nie jest zainstalowane, poniższej akcji nie będzie na liście — SWS to osobny, bardzo popularny dodatek do REAPERA, instalowany niezależnie z sws-extension.org). Z zainstalowanym SWS: zaznacz oba sąsiadujące, zachodzące na siebie itemy, Action List, wpisz **crossfade adjacent items**, **Enter** na wyniku **„SWS: Crossfade adjacent selected items (move edges of adjacent items)"**. **Potwierdzone w praktyce (obecność akcji na liście); samego efektu nie renderowałem).**

### 11.7 Eksport do MP4

1. **Ctrl+Alt+R** otwiera to samo okno „Render to File", co przy eksporcie audio (rozdział 8).
2. Dojdź Tabem do „Format:" (NVDA: „Format:, lista rozwijana, WAV") i **Strzałką w dół** przejdź do **„FFmpeg/libav encoder (video, compressed audio)"** — na liście jest bliżej końca, za WAV/AIFF/CAF/FLAC/MP3/OGG Opus/OGG Vorbis/WavPack/Raw PCM/Audio CD Image/DDP. **Potwierdzone w praktyce: strzałki w tej konkretnej liście formatów działają płynnie, bez zacinania się** (w odróżnieniu od listy presetów Video Processora z 11.4).
3. Po wybraniu FFmpeg dochodzą dodatkowe pola, każde jako osobna, podpisana kontrolka osiągalna Tabem: **„Video container format"** (domyślnie MPEG-4, czyli plik `.mp4`), **„Width"/"Height"** (domyślnie rozmiar z ustawień projektu, 11.1), **„Framerate"**, pole **„Video:"** z kodekiem (domyślnie **H.264**) i docelowym bitrate w kbps, pole **„Audio:"** z kodekiem (domyślnie **AAC**) i bitrate. **Potwierdzone w praktyce — wartości domyślne po wybraniu FFmpeg: MPEG-4, H.264 2048 kbps, AAC 128 kbps**, czyli standardowy, dobrze odtwarzający się plik MP4; nazwa pliku w polu „Render to:" automatycznie zmienia rozszerzenie na `.mp4`.
4. Dalej identycznie jak w rozdziale 8: nazwa pliku w „Render output file name", **Tab, aż usłyszysz** „Render 1 file, przycisk", **Enter**. Jeśli chcesz dograć normalizację głośności/limiter do finalnego pliku wideo, działa ten sam przycisk „Postprocess..." z punktu 8.12.

### 11.8 Ściąga: montaż wideo w skrócie

1. Instalacja (raz): `winget install Gyan.FFmpeg.Shared`, skopiuj 7 DLL-i (avcodec/avdevice/avfilter/avformat/avutil/swresample/swscale) do `%APPDATA%\REAPER\UserPlugins`. Sprawdź: F4 → „video processor show decoder" → Enter, albo lista Format w oknie renderu.
2. Rozmiar wideo projektu: Alt+Enter, Strzałka w prawo do zakładki „Video" (nie Ctrl+Tab, nie Enter na pasku zakładek!), Tab kilka razy do „Preferred video size" (szerokość, Tab, wysokość), Enter.
3. Import klipu: Ctrl+I, pełna ścieżka, Enter (Insert bez Ctrl nie działa).
4. Cięcie: Tab/S jak przy audio. Kontrola itemu: Ctrl+Prawo/Lewo (nie Ctrl+Shift+Spacja). Długość itemu: F2 → Length → Enter (+ Loop source przy powtarzaniu).
5. Plansza z tekstem: F4 „insert dedicated video processor item” → Enter. Ctrl+F (okno FX). Lista presetów: litera O ×2 → „Overlay: Text/Timecode” (strzałki w dół mogą się zaciąć — wtedy litery, nie strzałki). Tekst: Tab do pola kodu, Ctrl+Home, Dół, Home, Shift+End, wpisz/wklej `#text="...";`, Ctrl+Enter.
6. Logo: Ctrl+I obrazek → Ctrl+F → dodaj Video Processor → litera O ×1 → „Overlay: Image overlay” → ustaw opacity/zoom/offset. F2 → Length na całą długość filmu.
7. Fade: F4 „set fade in length”/„set fade out length” → Enter (albo Ctrl+Alt+I/O jak przy audio). Crossfade: wymaga SWS, F4 „crossfade adjacent items”.
8. Eksport: Ctrl+Alt+R, Format → strzałki w dół do „FFmpeg/libav encoder”, sprawdź Video container/Width/Height/Video/Audio (domyślnie MPEG-4/H.264/AAC), Render 1 file, Enter.

## 12. Rozwiązywanie problemów

- **NVDA milczy po skrótach:** sprawdź, czy nie otworzył się niewidoczny dialog (np. „Render Warning", okno aktualizacji). Zamknij go Esc.
- **Item „zniknął":** Ctrl+Z i sprawdź Ctrl+Shift+Space. Najczęstsza przyczyna: Ctrl+Prawo względem **zaznaczonego** itemu, nie kursora.
- **S mówi „0 items added":** zaznaczony jest inny item niż ten pod kursorem. Naciśnij **A** (zaznacza item pod kursorem i tnie).
- **Zmieniła się panorama ścieżki:** Alt+Lewo/Prawo (patrz rozdział 0). Wróć do „center".
- **„locking on" po naciśnięciu L:** naciśnij L jeszcze raz („locking off"). Zablokowane itemy nie reagują na część edycji.
- **Okno wtyczki nie pokazuje checkboxa ReaFIR:** tryb „Mode:" musi być „Subtract" (checkbox pojawia się tylko w nim).
- **Odszumianie robi z ciszy głośny szum albo wycina mowę:** profil szumu jest zły. Sprawdź, czy normalizowałeś ciszę razem z mową (rozdział 4.0), czy pętla obejmowała tylko ciszę i czy odznaczyłeś checkbox profilu przed zamknięciem okna.
- **Menu REAPER (Alt) w oknie FX jest niedostępne:** zamknij okno Esc i wróć do głównego widoku.
- **Na liście Format renderu nie ma „FFmpeg/libav encoder":** biblioteki FFmpeg nie zostały znalezione. Sprawdź, czy skopiowałeś pliki DLL z wariantu „Shared" (nie statycznego „full_build") do `%APPDATA%\REAPER\UserPlugins`, i uruchom ponownie kontrolę z 11.0.
- **Lista presetów Video Processora nie reaguje na Strzałkę w dół po pierwszym naciśnięciu:** nie próbuj dalej strzałek ani Alt+Dół (ten ostatni może przypadkiem zmienić parametr innej ścieżki). Użyj metody „pisanie litery" z rozdziału 11.4 — jest szybsza i nie ma tego problemu.
- **Zaraz po dodaniu Video Processora Tab nie trafia na listę presetów:** to znany, potwierdzony w praktyce stan świeżo dodanej, nieskonfigurowanej wtyczki. Potrzebne jedno kliknięcie myszą w polu listy presetów (np. prośba o pomoc osoby widzącej) — po nim lista wchodzi do normalnej kolejności Tab/Shift+Tab.
- **W oknie konfiguracji OSARA nie ma opcji „accessible video code editor" (albo podobnej) wspominanej w starszych notatkach:** w wersji sprawdzonej w tej instrukcji (REAPER 7.84 + aktualna OSARA) taka opcja nie istnieje w oknie „OSARA Configuration" — sprawdziłem wszystkie pola tego okna. Jeśli korzystasz z innej wersji OSARA, sprawdź samodzielnie listę pól w tym oknie, zanim założysz, że ta opcja tam jest.
