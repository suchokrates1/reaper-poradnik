# Montaż podcastu w REAPERZE — poradnik dla osób słabowidzących

Ten poradnik pokazuje krok po kroku, jak zmontować odcinek podcastu w programie REAPER: nagranie, cięcie, odszumianie, korekcja głosu, dodanie muzyki w tle z automatycznym przyciszaniem i eksport do MP3. Każdy krok jest opisany tak, żeby dało się go wykonać, patrząc na ekran: dużą czcionką, z wyraźnym kontrastem i ze zrzutami ekranu, na których czerwona ramka i strzałka pokazują dokładnie, co kliknąć.

**Jak dobierane są polecenia.** Tam, gdzie szybciej i pewniej jest kliknąć myszą — zaznaczenie zakresu na osi czasu, kliknięcie przycisku w oknie dialogowym, zaznaczenie checkboxa, wybór z listy rozwijanej, wpisanie liczby w polu — poradnik tak właśnie to opisuje. Podstawowe skróty klawiszowe zostają jednak jako skrót, bo są krótsze i bardziej oczywiste niż szukanie tego samego w menu — zarówno jednoklawiszowe: **S** (przecięcie w miejscu kursora), **A** (zaznacz i przetnij item pod kursorem), **F** (otwarcie efektów na ścieżce), **I** (okno routingu), **F7** (uzbrojenie ścieżki), **F8** (wyłączenie podsłuchu), **R** (start nagrywania), **Spacja** (play/stop), **Delete** (usunięcie zaznaczonego fragmentu), jak i te podstawowe dwuklawiszowe: **Ctrl+T** (nowa ścieżka), **Ctrl+I** (import pliku), **Ctrl+A** (zaznacz wszystkie fragmenty), **Ctrl+R** (włącz/wyłącz pętlę), **Ctrl+Shift+N** (okno normalizacji), **Ctrl+Alt+R** (okno renderu), **Ctrl+Z** (cofnięcie pomyłki) — a także wpisanie nazwy efektu w polu wyszukiwania zamiast klikania po folderach wtyczek. Przy każdym z tych kroków poradnik podaje **oba sposoby**: skrót klawiszowy i odpowiadający mu przycisk albo pozycję menu — wybierz, co Ci wygodniej, albo użyj skrótu, jeśli klikanie w dany element jest niewygodne.

Zrzuty ekranu pochodzą z REAPERA w wersji 7.82 na komputerze autora poradnika, z projektem testowym nagranym specjalnie na potrzeby tego materiału. Ekrany instalatorów REAPERA, SWS i OSARA nie zostały sfotografowane przez autora — rozdział instalacyjny opisuje kroki na podstawie oficjalnych stron tych programów; jeśli okno instalatora będzie wyglądać nieco inaczej niż opisano (np. inny numer wersji), działaj według napisów na ekranie — instalatory tych trzech programów to zwykłe, krótkie kreatory „Dalej / Zgadzam się / Zainstaluj”.

## 0. Czego potrzebujesz i jak to zainstalować

### 0.1 REAPER

1. Wejdź na oficjalną stronę [reaper.fm/download.php](https://www.reaper.fm/download.php).
2. Strona sama rozpoznaje Twój system (Windows). Kliknij duży przycisk pobierania wersji dla Windows (64-bit). Plik instalacyjny ma nazwę w stylu `reaper(numer wersji)_x64-install.exe`, np. `reaper784_x64-install.exe` — numer wersji może być nowszy, to nie ma znaczenia.
3. Uruchom pobrany plik (dwuklik). Instalator REAPERA to prosty kreator: **Next** (Dalej), zaakceptuj licencję (**I Agree**), zostaw domyślny folder instalacji, **Install**, na końcu **Finish** albo **Run REAPER**.
4. REAPER działa w pełni za darmo przez 60 dni oceny, a po tym czasie nadal działa — program jedynie przypomina o zakupie licencji. Na potrzeby warsztatów wersja ewaluacyjna wystarcza.

Zrzuty ekranu w dalszej części poradnika pochodzą z REAPERA w wersji 7.82.

### 0.2 Rozszerzenie SWS

SWS to dodatkowy pakiet funkcji, z którego korzysta też OSARA (czytnik ekranu) — zainstaluj go zaraz po REAPERZE, nawet jeśli sam nie używasz NVDA.

1. Wejdź na stronę [sws-extension.org](https://www.sws-extension.org/).
2. W sekcji pobierania wybierz instalator dla Windows (plik `.exe`).
3. Uruchom instalator. REAPER musi być zamknięty podczas instalacji SWS — jeśli jest otwarty, instalator o tym poinformuje. Kliknij **Next**, zaakceptuj licencję, **Install**, **Finish**.

### 0.3 OSARA (dla osób korzystających z czytnika ekranu)

Jeśli Ty lub ktoś z Twojego zespołu montuje słuchem razem z czytnikiem ekranu (NVDA), doinstaluj też OSARA — ten poradnik jest jednak pisany pod kątem pracy wzrokowej i nie zakłada używania czytnika ekranu.

1. Wejdź na stronę [osara.reaperaccessibility.com](https://osara.reaperaccessibility.com/) albo na stronę wydań na GitHubie: [github.com/jcsteh/osara/releases](https://github.com/jcsteh/osara/releases).
2. Pobierz najnowszy instalator dla Windows (plik `.exe`, nazwa w stylu `osara_(numer wersji).exe`).
3. Zamknij REAPERA, uruchom instalator, **Next**, **Install**, **Finish**.

### 0.4 Pierwsze uruchomienie

Po instalacji uruchom REAPERA (ikona na pulpicie albo w menu Start). Przy pierwszym uruchomieniu może pojawić się okno z pytaniem o ustawienia — możesz je zamknąć domyślnymi opcjami (**OK** / **Close**). Zobaczysz puste okno programu z paskiem narzędzi u góry i pustym obszarem ścieżek poniżej — od tego miejsca zaczyna się rozdział 1.

## 1. Przygotowanie projektu (jednorazowo)

Na początku warto ustawić dwie rzeczy, które ułatwiają pracę w całym projekcie.

1. **Linijka czasu w minutach i sekundach.** Kliknij menu **View** na górnym pasku, a potem pozycję **Time unit for ruler**. Z rozwiniętej listy kliknij **Minutes:Seconds**. Odtąd czas na osi i w oknach pokazuje się jako minuty i sekundy, a nie takty muzyczne.
2. **Tryb ripple** (czyli automatyczne przesuwanie reszty nagrania po usunięciu fragmentu, żeby nie zostawała dziura w miejscu cięcia) włącza i wyłącza się klawiszem **Alt+Shift+P** — to jeden z tych drobnych skrótów, które łatwiej nacisnąć niż szukać w menu. Naciskanie go po kolei przełącza: ripple tylko na bieżącej ścieżce → ripple na wszystkich ścieżkach → ripple wyłączony. Do wycinania fragmentów z podcastu ustaw **„ripple all tracks”** (wszystkie ścieżki), do przesuwania pojedynczych itemów — wyłącz ripple. Który tryb jest aktywny, widać w prawym górnym rogu paska narzędzi, przy ikonach ripple.
3. **Crossfade między itemami** (czyli płynne przejście dźwiękowe w miejscu cięcia, bez „kliknięcia") jest domyślnie włączony i zwykle nie trzeba go ruszać.

## 2. Nowa ścieżka, uzbrojenie, nagranie

**Najważniejsze: nagranie musi zaczynać się ciszą (tło pomieszczenia), minimum 3–5 sekund, zanim cokolwiek powiesz.** Z tej ciszy zbudujemy później profil szumu do odszumiania.

1. Kliknij menu **Track** na górnym pasku, a potem **Insert new track** (albo naciśnij **Ctrl+T** — robi dokładnie to samo). Na liście ścieżek pojawi się nowa, pusta ścieżka.

   ![Menu Track z zaznaczoną pozycją Insert new track](figs/track_menu.jpg)

2. Kliknij dwukrotnie w pole z nazwą ścieżki (domyślnie „Track 1”) w nagłówku ścieżki po lewej stronie. Pole zmienia się w edytowalny tekst — wpisz **Mowa** i naciśnij **Enter**.

   ![Pole nazwy ścieżki gotowe do edycji](figs/track_name.jpg)

3. Naciśnij klawisz **F7**, żeby uzbroić zaznaczoną ścieżkę do nagrywania — to podstawowy, jednoklawiszowy skrót, szybszy niż szukanie przycisku. Czerwona ikonka **Record Arm** w nagłówku ścieżki zaświeci się. (Ten sam efekt da kliknięcie w tę ikonkę myszą.)

   ![Kliknięcie ikony Record Arm na ścieżce](figs/armed.jpg)

4. Naciśnij klawisz **F8** dwa razy, żeby wyłączyć podsłuch na żywo (nie chcesz słyszeć siebie z opóźnieniem podczas nagrywania). Ikonka głośnika obok przycisku uzbrojenia zmieni wygląd, pokazując, że monitoring jest wyłączony. (Ten sam efekt da kliknięcie w tę ikonkę myszą.)

   ![Kliknięcie ikony monitoringu, żeby wyłączyć podsłuch](figs/monitor.jpg)

5. Naciśnij klawisz **R**, żeby rozpocząć nagrywanie (albo kliknij czerwony okrągły przycisk **Record** na pasku transportu u góry okna — działa tak samo).

   ![Przycisk Record na pasku transportu](figs/record.jpg)

6. **Milcz przez pierwsze 3–5 sekund**, potem zacznij mówić.
7. Naciśnij **Spację**, żeby zakończyć nagranie (albo kliknij kwadratowy przycisk **Stop** na pasku transportu).

   ![Przycisk Stop na pasku transportu](figs/stop.jpg)

8. Pojawi się okno „Select files to save or delete”. Kliknij przycisk **Save All**, żeby zapisać nagrany plik.

   ![Okno zapisu nagranych plików z przyciskiem Save All](figs/save.jpg)

## 3. Cięcie i cisza jako osobny fragment

### 3.1 Wskazanie miejsca myszą, cięcie klawiszem S

Miejsce cięcia wskazujesz wzrokiem i myszą (bo to trzeba zobaczyć na fali dźwiękowej), a samo cięcie robisz jednym klawiszem — to szybsze niż szukanie w menu za każdym razem.

1. Kliknij raz na fali dźwiękowej na ścieżce Mowa, dokładnie w miejscu, w którym zaczyna się pierwsze słowo (patrz na przebieg fali — cisza jest płaska, mowa „faluje”). W tym miejscu stanie pionowa kreska kursora edycji.

   ![Zaznaczony zakres czasu na osi, pierwsze słowo mowy](figs/click_cut.jpg)

2. Naciśnij klawisz **S** — nagranie zostanie przecięte dokładnie w miejscu kursora, na dwa fragmenty: lewy to cisza, prawy to mowa.

   Jeśli zamiast tego wolisz kliknąć myszą: kliknij menu **Item** na górnym pasku, a potem **Split items at cursor** (podziel item w miejscu kursora) — efekt jest identyczny, tylko wolniejszy.

   ![Menu Item z pozycją Split items at cursor](figs/item_menu.jpg)

**Jeśli po naciśnięciu S nic się nie zmienia:** najpewniej kursor stoi w innym fragmencie niż ten, który jest akurat zaznaczony. Naciśnij zamiast tego klawisz **A** — on sam zaznacza fragment pod kursorem i od razu go przecina, więc działa nawet wtedy, gdy S nic nie robi.

Fragment po lewej stronie cięcia (od początku nagrania do pierwszego słowa) to Twój **item ciszy** — będzie potrzebny w rozdziale 4.2 do zbudowania profilu szumu. Powtarzaj: klik w miejscu kolejnego cięcia + **S** (albo **A**, jeśli S nie zadziała), żeby podzielić dłuższe nagranie na części (np. przed i po błędzie, który chcesz wyciąć).

![Nagranie po przecięciu na dwa fragmenty](figs/split_result.jpg)

### 3.2 Zaznaczanie wszystkich fragmentów naraz

Czasem potrzebne jest zaznaczenie wszystkich itemów na raz (np. przed normalizacją w rozdziale 4.0). Kliknij menu **Item**, a potem **Select all** (albo naciśnij **Ctrl+A** — to samo zaznaczenie) — zaznaczą się wszystkie fragmenty na wszystkich ścieżkach.

![Menu Item z pozycją Select all](figs/item_select_all.jpg)

### 3.3 Usunięcie fragmentu

1. Kliknij na fragmencie (item), który chcesz usunąć — zaznaczy się na jasno.
2. Naciśnij klawisz **Delete** (to jeden z oczywistych skrótów — nie trzeba po niego sięgać do menu).
3. Jeśli się pomyliłeś, naciśnij **Ctrl+Z**, żeby cofnąć usunięcie.

Alternatywnie, z menu: kliknij **Item**, potem **Remove items**.

![Menu Item z pozycją Remove items](figs/remove_items.jpg)

Pamiętaj o trybie ripple z rozdziału 1: przy włączonym „ripple all tracks” usunięcie fragmentu automatycznie zasuwa dziurę, przesuwając resztę nagrania; przy wyłączonym ripple dziura zostaje (to nie szkodzi, jeśli i tak ustawisz potem fragmenty na osi względem muzyki — rozdział 5).

### 3.4 Odsłuchanie fragmentu

Kliknij na fragmencie, żeby go zaznaczyć, ustaw kursor na jego początku (klik na fali dźwiękowej w tym miejscu), a potem naciśnij **Spację**, żeby odsłuchać (albo kliknij zielony przycisk **Play** na pasku transportu). Naciśnij **Spację** ponownie, żeby zatrzymać.

![Pasek transportu z przyciskiem Play podczas odtwarzania](figs/play.jpg)

## 4. Efekty na ścieżce Mowa

Kolejność efektów na ścieżce mowy: **normalizacja → ReaFIR (odszumianie) → ReaGate (brama szumów) → ReaEQ (korekcja) → ReaComp (kompresor)**.

### 4.0 Normalizacja

Normalizacja to wyrównanie głośności nagrania do wskazanej wartości (w mierze LUFS — głośności tak, jak słyszy ją ucho). **Normalizujemy cały czas trwania nagrania naraz — ciszę razem z mową, jako jedną całość** — żeby cichy szum tła nie został sztucznie podgłośniony do poziomu mowy.

1. Zaznacz wszystkie fragmenty na ścieżce Mowa (**Item → Select all** albo **Ctrl+A**, patrz rozdział 3.2).
2. Kliknij menu **Item**, potem **Item processing**, a z rozwiniętego podmenu kliknij **Normalize items (peak/RMS/LUFS)…** (albo naciśnij **Ctrl+Shift+N** — otworzy to samo okno od razu).

   ![Menu Item → Item processing → Normalize items](figs/norm_dlg.jpg)

3. W otwartym oknie „Normalize Media Items” kliknij dwukrotnie pole liczbowe obok „Normalize to:”, wpisz **-18** i naciśnij **Tab** albo **Enter**.
4. Kliknij listę rozwijaną poniżej (domyślnie „Normalize each item separately”) i z rozwiniętej listy wybierz **„Normalize as if one long item”** — to jest kluczowe ustawienie: dzięki niemu cisza i mowa zmieniają głośność o tyle samo, zamiast cichy szum podbijać osobno.

   ![Okno Normalize Media Items z wybraną opcją Normalize as if one long item](figs/norm_dlg.jpg)

5. Kliknij **OK**.

### 4.1 Dodawanie efektów: zasada ogólna

1. Zaznacz ścieżkę, na której chcesz dodać efekt (klik na jej nagłówku), a potem naciśnij klawisz **F** — to jeden z oczywistych skrótów, znacznie szybszy niż szukanie przycisku FX w menu. Jeśli ścieżka nie ma jeszcze żadnych efektów, od razu otworzy się okno „Add FX to Track”.

   Alternatywnie: kliknij mały przycisk **FX** w nagłówku ścieżki.

   ![Przycisk FX w nagłówku ścieżki](figs/fx_button.jpg)

2. W polu wyszukiwania u góry okna wpisz nazwę efektu, np. **reafir** — to szybsze niż przechodzenie po folderach z wtyczkami po lewej stronie okna.
3. Na liście wyników poniżej kliknij znalezioną wtyczkę (np. „ReaFir (FFT EQ+Dynamics Processor) (Cockos)”), żeby ją zaznaczyć.
4. Kliknij przycisk **Add** w prawym dolnym rogu okna (albo kliknij dwukrotnie od razu na nazwie wtyczki na liście).

   ![Okno Add FX z wpisaną nazwą reafir i zaznaczonym wynikiem](figs/addfx_dlg.jpg)

5. Otworzy się okno efektu „FX: Track …”. Żeby dodać kolejny efekt do tej samej ścieżki, kliknij przycisk **Add** w lewym dolnym rogu tego okna i powtórz kroki 2–4.
6. Zamknij okno efektów przyciskiem **X** w prawym górnym rogu, kiedy skończysz ustawianie.

### 4.2 ReaFIR (odszumianie), krok po kroku

ReaFIR w trybie „Subtract” najpierw „słucha” samej ciszy tła i zapamiętuje jej widmo (profil szumu), a potem odejmuje ten szum od całego nagrania.

**Najpierw przygotuj pętlę ciszy w głównym oknie** — profil szumu buduje się podczas kilku–kilkunastu sekund słuchania ciszy, więc zapętlamy krótki fragment ciszy, żeby grał w kółko.

1. Zaznacz item ciszy (ten pierwszy fragment, przed pierwszym słowem — patrz rozdział 3.1).
2. Przeciągnij myszą po fali dźwiękowej item ciszy od początku do końca, żeby zaznaczyć dokładnie ten zakres na osi czasu (tak samo jak przy cięciu w rozdziale 3.1).

   ![Zaznaczony zakres ciszy na osi czasu](figs/loopsel.jpg)

3. Kliknij ikonę **pętli (Repeat)** na pasku transportu (albo naciśnij **Ctrl+R**), żeby włączyć zapętlenie zaznaczonego zakresu — ikona zaświeci się.

   ![Włączona ikona Repeat na pasku transportu](figs/repeat.jpg)

Teraz dodaj ReaFIR i ustaw tryb pracy:

1. Zaznacz ścieżkę Mowa, naciśnij **F** (albo kliknij przycisk FX), wpisz w wyszukiwarce **reafir**, kliknij wynik, **Add**.
2. W oknie efektu kliknij listę rozwijaną **„Mode:”** (domyślnie „EQ”) i z rozwiniętej listy wybierz **„Subtract”**.

   ![Lista rozwijana Mode z zaznaczoną pozycją Subtract](figs/fx_mode.jpg)

3. Zaznacz (kliknij) checkbox **„Automatically build noise profile (enable during noise)”** — to on uruchamia zbieranie profilu szumu. Pojawia się on tylko w trybie Subtract.

   ![Zaznaczony checkbox Automatically build noise profile](figs/subtract_chk.jpg)

**Procedura zebrania profilu szumu:**

1. Okno wtyczki ReaFIR jest otwarte, pętla ciszy ustawiona (patrz wyżej), checkbox profilu zaznaczony.
2. **Nie zamykaj okna wtyczki.** Naciśnij **Spację** (albo kliknij zielony przycisk **Play** na pasku transportu) — zacznie grać zapętlona cisza, a profil szumu będzie się budował. Zostaw to na 5–10 sekund (kilka przebiegów pętli).

   ![Odtwarzanie zapętlonej ciszy, profil szumu w trakcie budowania](figs/profile.jpg)

3. Naciśnij **Spację** jeszcze raz, żeby zatrzymać odtwarzanie. Natychmiast **odznacz** checkbox „Automatically build noise profile” (klik), żeby zamrozić zebrany profil.

   ![Odznaczony checkbox po zakończeniu zbierania profilu](figs/unchecked.jpg)

4. Dopiero teraz zamknij okno efektu (przycisk **X**). Jeśli zamkniesz okno przy zaznaczonym checkboxie, ReaFIR może dalej zbierać profil z całego odtwarzanego materiału, także z mowy — wtedy mowa zacznie być wycinana.
5. Wyłącz pętlę (klik na ikonę Repeat, żeby zgasła, albo **Ctrl+R** jeszcze raz) — nie jest już potrzebna.

### 4.3 ReaGate (brama szumów)

ReaGate zamyka się i wycisza dźwięk, gdy jest cichszy od progu (np. szum między słowami), a otwiera, gdy mówisz.

1. Dodaj efekt **reagate** na ścieżce Mowa (sposób z rozdziału 4.1: F → wpisz nazwę → Add).
2. W oknie efektu kliknij dwukrotnie pole liczbowe przy suwaku **Threshold (dB)**, wpisz **-50**, naciśnij **Tab**.
3. Kliknij dwukrotnie pole liczbowe przy suwaku **Hold (ms)**, wpisz **100**, naciśnij **Tab**.
4. Kliknij dwukrotnie pole liczbowe przy suwaku **Release (ms)**, wpisz **250**, naciśnij **Tab**.

   ![Okno ReaGate z ustawionymi polami Threshold, Hold i Release](figs/gate.jpg)

**Threshold** to próg, poniżej którego brama się zamyka. **Hold** to czas, przez jaki brama zostaje jeszcze otwarta po spadku poniżej progu (żeby nie uciąć końcówek słów). **Release** to czas płynnego domykania. Jeśli brama ucina końcówki słów, obniż próg (np. do −55).

### 4.4 ReaEQ (korekcja) — rozróżnienie męski/żeński głos

ReaEQ podbija lub obniża wybrane pasma częstotliwości. Każde pasmo ma: typ filtra, częstotliwość środkową (Hz), wzmocnienie (Gain, dB) i szerokość (Bandwidth, oktawy). Dodaj efekt **reaeq** na ścieżce Mowa (F → wpisz nazwę → Add) i ustaw trzy pasma — w oknie efektu pasma przełączasz, klikając zakładki **1**, **2**, **3** u góry.

**Pasmo 1 — filtr górnoprzepustowy, wycina buczenie i dudnienie.**

1. Kliknij zakładkę **1**.
2. Kliknij listę rozwijaną **Type:** (domyślnie „Low Shelf”) i wybierz **High Pass**.
3. Kliknij dwukrotnie pole **Frequency (Hz)**, wpisz **90** dla głosu męskiego (dla żeńskiego **100**), naciśnij **Tab**.

   ![Pasmo 1 ReaEQ: typ High Pass, częstotliwość 90 Hz](figs/eq1.jpg)

**Pasmo 2 — obniżenie „zmulenia” głosu.**

1. Kliknij zakładkę **2** (domyślny typ „Band” zostaje bez zmian).
2. Kliknij dwukrotnie pole **Frequency (Hz)**, wpisz **250** (męski) / **300** (żeński), **Tab**.
3. Kliknij dwukrotnie pole **Gain (dB)**, wpisz **-3** (męski) / **-2** (żeński), **Tab**.
4. Kliknij dwukrotnie pole **Bandwidth (oct)**, wpisz **1**, **Tab**.

   ![Pasmo 2 ReaEQ: 250 Hz, -3 dB, szerokość 1](figs/eq2.jpg)

**Pasmo 3 — obecność i czytelność głosu (podbijamy).**

1. Kliknij zakładkę **3**.
2. Kliknij dwukrotnie pole **Frequency (Hz)**, wpisz **3500** (męski) / **4000** (żeński), **Tab**.
3. Kliknij dwukrotnie pole **Gain (dB)**, wpisz **2**, **Tab**.
4. Kliknij dwukrotnie pole **Bandwidth (oct)**, wpisz **1**, **Tab**.

   ![Pasmo 3 ReaEQ: 3500 Hz, +2 dB, szerokość 1](figs/eq3.jpg)

Wartości dla głosu żeńskiego (100 Hz, 300 Hz, 4000 Hz) są zalecane; sam sposób wpisywania jest sprawdzony identycznie jak dla wartości męskich.

### 4.5 ReaComp (kompresor)

ReaComp zmniejsza różnicę między cichymi a głośnymi fragmentami mowy. Dodaj efekt **reacomp** na ścieżce Mowa.

1. Kliknij dwukrotnie pole **Threshold (dB)**, wpisz **-18**, **Tab**.
2. Kliknij dwukrotnie pole **Attack (ms)**, wpisz **10**, **Tab**.
3. Kliknij dwukrotnie pole **Release (ms)**, wpisz **150**, **Tab**.
4. Kliknij dwukrotnie pole **Ratio (:1)**, wpisz **3**, **Tab**.

   ![Okno ReaComp z ustawionymi Threshold, Attack, Release i Ratio](figs/comp.jpg)

Te wartości są takie same dla obu płci. Przy bardzo dynamicznym głosie (krzyki/szepty) obniż próg do −22.

Kolejność efektów na liście w oknie FX (po lewej) powinna wyglądać tak: ReaFir, ReaGate, ReaEQ, ReaComp — każdy po kolei przetwarza dźwięk.

![Lista czterech efektów na ścieżce Mowa: ReaFir, ReaGate, ReaEQ, ReaComp](figs/comp.jpg)

### 4.6 Łańcuchy efektów (FX chains): kopiowanie, zapisywanie, wczytywanie

Łańcuch efektów (FX chain) to cały zestaw wtyczek ze ścieżki — np. ReaFir + ReaGate + ReaEQ + ReaComp razem z ich ustawieniami — zapisany jako jedna całość. Dzięki temu nie trzeba za każdym razem dodawać i ustawiać czterech wtyczek z osobna: albo kopiujesz gotowy łańcuch na inną ścieżkę w tym samym projekcie, albo zapisujesz go raz na dysk i wczytujesz w dowolnym innym projekcie.

**Szybkie skopiowanie łańcucha na inną ścieżkę (bez zapisywania pliku):**

1. Otwórz okno FX ścieżki ze skończonym łańcuchem (klik na nagłówku ścieżki, **F**). Na liście wtyczek po lewej stronie okna zaznacz wszystkie: kliknij pierwszą, przytrzymaj **Shift** i kliknij ostatnią (albo naciśnij **Ctrl+A**, gdy fokus jest na liście).
2. Naciśnij **Ctrl+C** — kopiuje zaznaczone wtyczki do schowka.
3. Otwórz okno FX ścieżki docelowej (klik na nagłówku, **F**). Jeśli ścieżka nie ma jeszcze żadnych efektów, REAPER od razu otworzy też okno „Add FX" na wierzchu — **uwaga: zamknięcie go przyciskiem X albo Cancel zamyka całe okno FX razem z nim, a nie tylko „Add FX"**. Żeby zostać w pustym, ale otwartym oknie FX, najprościej dodać w ten sposób jakąkolwiek wtyczkę (np. wpisz jej nazwę i kliknij **Add**), a potem zaznaczyć ją na liście i od razu usunąć klawiszem **Delete** — okno FX zostaje otwarte i puste, gotowe do wklejenia. **Potwierdzone w praktyce.**
4. Kliknij w pustym obszarze listy wtyczek i naciśnij **Ctrl+V** — wkleja cały skopiowany łańcuch razem z ustawieniami. **Potwierdzone w praktyce.**

**Zapisanie łańcucha na stałe (do użycia w innych projektach):**

1. W oknie FX zaznacz wtyczki do zapisania (jak wyżej: klik + Shift+klik, albo Ctrl+A dla całego łańcucha).
2. Naciśnij **Ctrl+S** — otwiera się okno zapisu łańcucha. Wpisz nazwę (np. `Mowa-podcast`) i zapisz — REAPER zachowuje plik `.RfxChain` w swoim folderze z łańcuchami.

**Wczytanie zapisanego łańcucha:**

- W oknie „Add FX" (ten sam ekran, co przy dodawaniu pojedynczej wtyczki — rozdział 4.1) wpisz w polu wyszukiwania nazwę zapisanego łańcucha — zwykle pojawia się na liście wyników obok zwykłych wtyczek. Kliknij go i **Add**, tak samo jak zwykłą wtyczkę.
- Alternatywnie: kliknij prawym przyciskiem myszy w pustym miejscu listy wtyczek w oknie FX, wejdź w podmenu **„FX chains"**, a w nim kliknij **„Load FX chain..."** — otworzy się okno wyboru pliku, w którym wskazujesz zapisany `.RfxChain`. W tym samym podmenu „FX chains" znajdziesz też „Save selected FX as chain..." i „Save all FX as chain..." — alternatywę dla zwykłego Ctrl+S z punktu wyżej. **Potwierdzone w praktyce: pozycja jest w podmenu, nie bezpośrednio w menu głównym.**

**Usunięcie pojedynczej wtyczki z łańcucha:** kliknij ją na liście w oknie FX i naciśnij **Delete**.

**Tymczasowe wyłączenie wtyczki bez usuwania jej z łańcucha:** w oknie samej wtyczki odznacz checkbox **„FX Active"** — dźwięk przechodzi przez nią bez przetwarzania, a ustawienia zostają zapamiętane na wypadek, gdybyś chciał ją z powrotem włączyć.

## 5. Ścieżka z muzyką, pozycja względem mowy i autoduck (sidechain)

Autoduck (sidechain) to automatyczne przyciszanie muzyki, gdy ktoś mówi: kompresor na ścieżce muzyki „podsłuchuje” ścieżkę mowy i przycisza muzykę, kiedy wykryje mowę.

### 5.1 Nowa ścieżka i import muzyki

1. Kliknij **Track → Insert new track** albo **Ctrl+T** (tak jak w rozdziale 2), nazwij ją **Muzyka** (dwuklik na nazwie, wpisz, Enter).
2. Kliknij menu **Insert**, a potem **Media file…** (albo naciśnij **Ctrl+I** — to samo okno).

   ![Menu Insert z pozycją Media file](figs/insert_menu.jpg)

3. W oknie wyboru pliku kliknij w pole nazwy pliku, wpisz lub wklej pełną ścieżkę do pliku muzyki, i kliknij **Otwórz**.

   ![Okno importu pliku z wpisaną ścieżką do pliku muzyki](figs/import_dlg.jpg)

4. Muzyka pojawi się na ścieżce jako nowy fragment.

   ![Zaimportowany fragment muzyki na ścieżce](figs/imported.jpg)

**Wariant: wklejenie pliku ze schowka (Ctrl+V).** Jeśli masz plik audio skopiowany w Eksploratorze Windows (zaznacz plik, **Ctrl+C**), możesz go wkleić na ścieżkę bez okna importu: kliknij na ścieżkę docelową w miejscu, gdzie ma się zacząć fragment, i naciśnij **Ctrl+V** w oknie głównym REAPERA (nie w Eksploratorze). Plik ląduje na ścieżce tak samo, jak przy imporcie — to po prostu krótsza droga, gdy masz plik akurat skopiowany. Ta sama sztuczka działa też do szybkiego powielenia istniejącego fragmentu w projekcie: kliknij na nim, **Ctrl+C**, kliknij w nowym miejscu (na tej samej albo innej ścieżce), **Ctrl+V**.

### 5.2 Ustawienie pozycji mowy względem muzyki

Chcesz np. 10 sekund samej muzyki na wstępie, a potem wejście mowy.

1. Kliknij dwukrotnie na pierwszym fragmencie mowy, który ma być początkiem wypowiedzi — otworzy się okno **„Media Item Properties”**.
2. Kliknij dwukrotnie pole **Position**, wpisz **10** (sekund), naciśnij **Tab** — fragment mowy przesunie się na 10. sekundę.

   ![Okno Media Item Properties z ustawioną pozycją 10 sekund](figs/itemprops_pos.jpg)

3. Kliknij **OK**, żeby zatwierdzić.

Jeśli mowa składa się z wielu fragmentów, które muszą przesunąć się razem, zachowując odstępy między sobą: zaznacz je wszystkie (**Item → Select all** albo **Ctrl+A**), a potem przeciągnij myszą zaznaczoną grupę w prawo wzdłuż osi czasu, aż pierwszy fragment znajdzie się we właściwym miejscu — pozostałe przesuną się razem z nim, zachowując odległości.

### 5.3 Routing sidechain na ścieżce Muzyka

1. Kliknij nagłówek ścieżki **Muzyka**, żeby ją zaznaczyć, a potem naciśnij klawisz **I** — otworzy się okno „Routing for track: Muzyka”. (Ten sam efekt da kliknięcie przycisku **Route** w nagłówku ścieżki.)

   ![Przycisk Route w nagłówku ścieżki Muzyka](figs/route_btn.jpg)

2. Kliknij listę rozwijaną **„Track channels:”** (domyślnie „2”) i wybierz **„4”** — ścieżka Muzyka przyjmie teraz 4 kanały: 1–2 to sama muzyka, 3–4 to sygnał sterujący z mowy.

   ![Lista Track channels z wybraną wartością 4](figs/route_ch.jpg)

3. W sekcji **„Receives”** kliknij listę rozwijaną **„Add new receive…”** i z rozwiniętej listy wybierz ścieżkę **„1: Mowa”** — połączenie doda się od razu, bez dodatkowego potwierdzania.

   ![Lista Receives z wybraną ścieżką 1: Mowa](figs/route_recv.jpg)

4. Pojawi się wiersz „Receive from track 1 'Mowa'”. Po prawej stronie tego wiersza kliknij małą listę rozwijaną z kanałem docelowym (domyślnie „1/2”) i wybierz **„3/4”** — to kieruje sygnał mowy na kanały 3–4, czyli te, które będą sterować przyciszaniem.

   ![Lista kanału docelowego receive ustawiona na 3/4](figs/route_dest.jpg)

5. Zamknij okno routingu przyciskiem **X**.

   ![Zakończony routing: kanał docelowy 3/4 widoczny w oknie](figs/route_done.jpg)

### 5.4 ReaComp na ścieżce Muzyka (autoduck)

1. Na zaznaczonej ścieżce Muzyka dodaj efekt **reacomp** (F → wpisz nazwę → Add).
2. Kliknij dwukrotnie pole **Threshold (dB)**, wpisz **-35**, **Tab**.
3. Kliknij dwukrotnie pole **Attack (ms)**, wpisz **20**, **Tab**.
4. Kliknij dwukrotnie pole **Release (ms)**, wpisz **500**, **Tab**.
5. Kliknij dwukrotnie pole **Ratio (:1)**, wpisz **6**, **Tab**.

   ![ReaComp na ścieżce Muzyka z ustawionymi parametrami](figs/comp_aux.jpg)

6. Kliknij listę rozwijaną **„Detector input:”** (domyślnie „Main Inputs”) i wybierz **„Auxiliary Inputs”** — dzięki temu kompresor „słucha” kanałów 3–4, czyli mowy z receive, a nie samej muzyki.

   ![Lista Detector input z wybraną opcją Auxiliary Inputs](figs/comp_aux.jpg)

Efekt: gdy mowa gra, muzyka jest przyciszana; po zakończeniu mowy muzyka wraca do pełnej głośności w ciągu pół sekundy. Głębsze przyciszanie — niższy próg (np. −40) albo wyższy ratio (np. 8); wolniejszy powrót — release 800.

## 6. Fade in i fade out muzyki

Fade to stopniowe narastanie głośności na początku (fade in) albo wyciszanie na końcu (fade out), dzięki czemu muzyka nie wchodzi i nie urywa się nagle.

1. Kliknij dwukrotnie na fragmencie muzyki — otworzy się okno **„Media Item Properties”**.
2. Znajdź pola **„Fade in”** i **„Fade out”** w górnej części okna. Kliknij dwukrotnie pole fade in, wpisz czas narastania w sekundach (np. **3**), **Tab**.
3. Kliknij dwukrotnie pole fade out, wpisz czas wyciszania (np. **5**), **Tab**.
4. Kliknij **OK**.

Przeciąganie myszą za róg fragmentu bywa niepewne — łatwo przez przypadek przesunąć lub zmienić rozmiar całego fragmentu zamiast ustawić fade. Dlatego pewniejsze jest wpisanie dokładnych wartości w oknie właściwości, jak wyżej.

**Wariant klawiszowy** (jeśli wolisz, zamiast okna właściwości): ustaw kursor edycji w miejscu, gdzie fade ma się skończyć (**Ctrl+J**, wpisz czas, np. `0:03`, Enter), zaznacz item muzyki i naciśnij **Ctrl+Alt+I** — zrobi fade in od początku itemu do kursora. Analogicznie dla fade out: kursor w miejscu, gdzie ma się zacząć wyciszanie, i **Ctrl+Alt+O**.

## 7. Muzyka na całą długość podcastu, bez słyszalnych cięć

Gdy podcast jest dłuższy niż plik muzyczny, nie kopiuj ręcznie fragmentu — wykorzystaj zapętlenie źródła (fragment powtarza swoją zawartość, gdy go wydłużysz) i wydłuż go do końca podcastu w oknie właściwości.

1. Kliknij dwukrotnie na fragmencie muzyki, żeby otworzyć **„Media Item Properties”**.
2. Sprawdź, że zaznaczony jest checkbox **„Loop source”** (zwykle jest zaznaczony domyślnie po imporcie) — jeśli nie, kliknij go.
3. Kliknij dwukrotnie pole **„Length”**, wpisz długość całego podcastu w sekundach (np. jeśli podcast trwa 3 minuty: **180**), **Tab**.

   ![Okno właściwości muzyki z zaznaczonym Loop source i ustawioną długością](figs/music_props.jpg)

4. Kliknij **OK**. Fragment muzyki ma teraz długość całego podcastu i powtarza się sam w pętli.
5. Dodaj fade out na końcu (rozdział 6), żeby zakończenie nie było nagłe.

**Ważne: zapętlenie w REAPERZE jest twarde** (bez automatycznego płynnego przejścia w miejscu łączenia pętli). Żeby uniknąć słyszalnych cięć:

- Najprościej: wybierz muzykę zrobioną jako loop — czyli taką, w której koniec płynnie przechodzi w początek (utwory oznaczone jako „loopable” w bibliotekach royalty-free).
- Jeśli masz wątpliwości co do jakości pętli, odsłuchaj miejsce łączenia: kliknij na osi czasu tuż przed końcem pierwszego przebiegu pętli (np. jeśli muzyka ma 75 sekund — kliknij w okolicy 1:12), a potem kliknij **Play** i posłuchaj przejścia.

## 8. Eksport do MP3

Eksport (render) to zapisanie całego podcastu — wszystkich ścieżek razem — do jednego pliku audio.

1. Kliknij menu **File**, a potem **Render…** (albo naciśnij **Ctrl+Alt+R** — to samo okno; ewentualnie kliknij ikonę renderu na pasku narzędzi, jeśli jest widoczna).

   ![Okno Render to File](figs/render.jpg)

2. W otwartym oknie „Render to File” kliknij w pole **„File name”**, wpisz nazwę pliku bez rozszerzenia, np. **odcinek01**.
3. Kliknij listę rozwijaną **„Format:”** (domyślnie „WAV”) i wybierz **„MP3 (encoder by LAME project)”**.

   ![Lista Format z zaznaczoną pozycją MP3](figs/fmt_list.jpg)

4. Pojawią się dodatkowe pola: kliknij listę **„Mode:”** i upewnij się, że wybrane jest **„Constant bitrate (CBR)”**, a w polu bitrate ustaw **128 kbps** (wystarcza dla mowy; dla muzyki stosuje się zwykle 192 kbps).
5. **Normalizacja i limiter przy renderze** (ustawia głośność całego odcinka na standard podcastowy): kliknij przycisk **„Postprocess…”**.

   ![Przycisk Postprocess w oknie Render to File](figs/post_btn.jpg)

6. W oknie „Postprocess Render” zaznacz checkbox **„Normalize:”**, zostaw typ „LUFS-I”, kliknij dwukrotnie pole docelowej głośności i wpisz **-16**.
7. Zaznacz checkbox **„Brickwall limit:”**, zostaw typ „Peak”, kliknij dwukrotnie pole limitu i wpisz **-1**.

   ![Okno Postprocess Render z zaznaczonymi Normalize i Brickwall limit](figs/post_set.jpg)

8. Zamknij okno przyciskiem **X** — ustawienia zapisują się automatycznie.
9. W oknie Render to File kliknij przycisk **„Render 1 file”**.

   ![Przycisk Render 1 file](figs/fmt_list.jpg)

10. Jeśli plik o tej nazwie już istnieje, pojawi się okno „Render Warning”. Kliknij **„Overwrite files”**, żeby nadpisać, albo **„Increment filenames”**, żeby zapisać jako nowy plik z kolejnym numerem.

    ![Okno Render Warning z przyciskiem Overwrite files](figs/overwrite.jpg)

11. Po zakończeniu renderu zobaczysz pasek „Finished in …” i statystyki głośności pliku. Kliknij **„Close”**, żeby zamknąć okno.

    ![Zakończony render z widoczną informacją Finished](figs/finished.jpg)

## 9. Markery: oznaczanie miejsc w nagraniu

Marker to „pinezka" wstawiona w konkretnym miejscu na osi czasu, z własną nazwą — nie wpływa na dźwięk, służy tylko do szybkiego poruszania się po projekcie i zapamiętywania miejsc, do których chcesz wrócić: np. koniec intra, miejsce, gdzie ma wejść muzyka, fragment do ponownego przesłuchania, albo granice rozdziałów w dłuższym odcinku.

1. **Dodanie markera:** kliknij na fali dźwiękowej w miejscu, które chcesz oznaczyć — ustawi tam kursor — i naciśnij **M**. Marker powstaje natychmiast, bez żadnego okna, z kolejnym numerem jako tymczasową nazwą; pojawia się jako flaga na cienkim pasku tuż nad obszarem ścieżek. **Potwierdzone w praktyce.**

   Alternatywnie z myszą bez skrótu: kliknij prawym przyciskiem na pasku markerów (ten sam cienki pasek nad ścieżkami, tuż pod linijką czasu) w wybranym miejscu i wybierz z menu kontekstowego pozycję dotyczącą wstawienia markera w tym miejscu.

2. **Nawigacja:** klawisze **1–0** w górnym rzędzie klawiatury przenoszą od razu do markera o danym numerze (1–10) — **potwierdzone w praktyce.** Samego REAPERA (bez dodatków) nie ma domyślnego skrótu klawiszowego na „poprzedni/następny marker" — najprościej po prostu kliknąć flagę markera myszą; skrót dla klawiatury da się przypisać samemu w Action List.
3. **Zmiana nazwy markera:** kliknij dwukrotnie na jego nazwie na pasku markerów — otworzy się pole do edycji tekstu (to samo okno „Edit Marker", które otwiera też **Shift+M** naciśnięte, gdy kursor stoi dokładnie na markerze). Popraw nazwę, **Enter**.
4. **Przesunięcie markera:** przeciągnij jego flagę myszą w nowe miejsce na pasku.
5. **Usunięcie markera:** przytrzymaj **Alt** i kliknij na fladze markera — usuwa się od razu, bez okna potwierdzenia.

Markery nie mają wpływu na eksportowany plik — to wyłącznie pomoc nawigacyjna w samym REAPERZE, więc możesz ich używać swobodnie, bez obawy, że coś zepsują w gotowym nagraniu.

## 10. Ściąga: cały podcast w skrócie

1. **Track → Insert new track** (albo **Ctrl+T**), dwuklik na nazwie → „Mowa”, Enter. **F7** (uzbrojenie), **F8** dwa razy (wyłącz podsłuch), **R** (start nagrania). Najpierw 3–5 s ciszy, potem mowa. **Spacja** (stop), **Save All**.
2. Klik na fali dźwiękowej w miejscu pierwszego słowa, **S** (cisza jako osobny fragment; jeśli S nic nie robi — **A**). Dalsze cięcia tak samo. Usuwanie fragmentu: klik na nim, **Delete**.
3. Normalizacja: **Ctrl+A** (zaznacz wszystko), **Ctrl+Shift+N** (okno normalizacji), wpisz **-18**, wybierz **„Normalize as if one long item”**, **OK**.
4. Odszumianie: zaznacz myszą zakres ciszy, **Ctrl+R** (pętla). **F** → wpisz **reafir** → **Add**. Mode: **Subtract**. Zaznacz **„Automatically build noise profile”**, **Spacja** (5–10 s), **Spacja** (stop), odznacz checkbox, zamknij okno, **Ctrl+R** (wyłącz pętlę).
5. ReaGate (Threshold −50, Hold 100, Release 250). ReaEQ (pasmo 1: High Pass 90/100 Hz; pasmo 2: 250/300 Hz, −3/−2 dB; pasmo 3: 3500/4000 Hz, +2 dB). ReaComp (−18, 10, 150, 3).
6. Nowa ścieżka „Muzyka” (**Ctrl+T**), **Ctrl+I** (import pliku). Dwuklik na fragmencie mowy → Position **10** s w oknie właściwości.
7. Na ścieżce Muzyka: klawisz **I** (routing), Track channels **4**, Receives → **1: Mowa**, kanał docelowy **3/4**. **F** → **reacomp** → Threshold −35, Attack 20, Release 500, Ratio 6, Detector input → **Auxiliary Inputs**.
8. Fade: dwuklik na fragmencie muzyki → pola Fade in / Fade out w oknie właściwości (albo kursor + **Ctrl+Alt+I** / **Ctrl+Alt+O**).
9. Długi podcast: w oknie właściwości muzyki zaznacz **Loop source**, ustaw **Length** na długość podcastu.
10. **Ctrl+Alt+R** (render), nazwa pliku, Format → **MP3**, **Postprocess** (Normalize −16 LUFS-I, Brickwall limit −1 dB), **Render 1 file**.
11. FX chain na inną ścieżkę: w oknie FX zaznacz wtyczki, **Ctrl+C**, na nowej ścieżce otwórz puste okno FX, **Ctrl+V**. Zapis na stałe: **Ctrl+S** w oknie FX.
12. Marker: klik na fali + **M** (dodaj), klik na fladze albo klawisze **1–0** (nawigacja), dwuklik na nazwie albo Shift+M stojąc na markerze (zmiana nazwy), **Alt+klik** (usuń).

## 11. Rozwiązywanie problemów

- **Fragment „zniknął" z osi:** naciśnij **Ctrl+Z**, żeby cofnąć ostatnią zmianę, i sprawdź, czy przypadkiem nie przesunąłeś lub nie usunąłeś go przez pomyłkę.
- **Przeciąganie rogu fragmentu myszą zamiast fade zrobiło coś innego** (przesunęło lub zmieniło rozmiar całego fragmentu): cofnij **Ctrl+Z** i użyj pól Fade in / Fade out w oknie „Media Item Properties” (dwuklik na fragmencie) — to pewniejszy sposób niż przeciąganie uchwytu myszą.
- **Checkbox „Automatically build noise profile" nie jest widoczny w oknie ReaFIR:** sprawdź, czy tryb „Mode:" jest ustawiony na „Subtract" — checkbox pojawia się tylko w tym trybie.
- **Odszumianie robi z ciszy głośny szum albo wycina fragmenty mowy:** profil szumu jest zły. Sprawdź, czy normalizowałeś ciszę razem z mową naraz (rozdział 4.0), czy zakres pętli obejmował tylko ciszę, i czy odznaczyłeś checkbox profilu zaraz po zatrzymaniu odtwarzania, zanim zamknąłeś okno efektu.
- **Po kliknięciu „Render 1 file" nic się nie dzieje albo pojawia się ostrzeżenie o istniejącym pliku:** to normalne, jeśli plik o tej nazwie już istnieje — kliknij „Overwrite files" albo „Increment filenames” (patrz rozdział 8).
- **Nie widzę przycisku, o którym mowa w poradniku:** okna REAPERA można powiększać, przeciągając ich krawędź myszą — powiększ okno efektu albo okno dialogowe, jeśli przyciski są ścieśnione lub nieczytelne.
