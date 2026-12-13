Fable's review of the author's card ([`card.md`](card.md)), pasted by the author in the session of 2026-12-09; kept verbatim below the line (its status table arrived flattened, one cell per line, and is kept so).

---

Recenzja merytoryczna
Recenzja wykonana 9 grudnia 2026 r. przez model Fable w roli principal modellera, na podstawie pełnej treści dokumentu (rev. 33). Recenzent nie widział osadzonego schematu przepływu danych.
1. Werdykt ogólny
Koncepcja jest poprawna inżyniersko i dobrze przemyślana od strony oprogramowania. Model 2D barotropowy z granicą w Skagerraku i rozdzielonymi cieśninami to właściwa klasa narzędzia do spiętrzeń na Bałtyku. Słabe punkty leżą w trzech miejscach: poziom odniesienia i średni poziom morza, plan korekty wiatru oraz kontrakt zagnieżdżania dla modeli 3D i dla fal. Dokument nie odpowiada też na pytanie, które zada każdy recenzent: po co kolejny hindcast Bałtyku, skoro są GTSM-ERA5 i reanaliza Copernicus Marine. Odpowiedź istnieje (otwarty, odtwarzalny łańcuch do skali lokalnej dla polskiego brzegu i ujść rzek), ale trzeba ją postawić w centrum i zacząć od porównania z istniejącymi produktami. Zakres faz 5–6 jest za szeroki dla jednej osoby.
Mocne strony: wariant B granicy, jedna kalibracja dla wszystkich reżimów, odrzucenie wstawiania pomiarów punktowych w pole wiatru, wycięcie zalewów, metadane i odtwarzalność, UTC.
2. Uwagi krytyczne
K1. Poziom odniesienia i średni poziom morza są niedookreślone
• Problem. Zero modelu barotropowego to powierzchnia ekwipotencjalna z dowolnym przesunięciem. Zero BSCD2000 to NAP, a nie średni poziom morza; średni poziom Bałtyku leży nad nim o kilkanaście–dwadzieścia kilka cm i rośnie ku północnemu wschodowi. Statyczne MDT z Copernicus Marine jest odniesione do zera modelu NEMO, nie do BSCD2000, więc samo niczego nie zakotwicza.
• Czas. BSCD2000 ma epokę 2000.0 dla ruchów skorupy. Hindcast 1985–2024 nie zawiera trendu (GTSM na granicy to pływ i spiętrzenie), a mareografy zawierają wzrost poziomu morza i wypiętrzanie lądu, do ok. 1 cm/rok w Zatoce Botnickiej.
• Dlaczego ważne. W modelu potomnym SFINCS błąd przesunięcia przechodzi 1:1 w głębokość zalewu.
• Rekomendacja.
    ◦ Zdefiniować wynik jako anomalię względem średniego poziomu modelu plus osobną, wersjonowaną warstwę „średni poziom w BSCD2000 dla epoki X”.
    ◦ Warstwę kotwiczyć na mareografach z niwelacyjnie dowiązanym zerem (SMHI w RH2000, FMI w N2000, niemieckie w NHN, IMGW w PL-EVRF2007-NH); MDT służy tylko do interpolacji między nimi.
    ◦ Walidację dynamiki prowadzić na szeregach z usuniętą średnią roczną, a przesunięcie absolutne walidować osobno.
    ◦ Nie opierać tego na platformach Copernicus Marine in situ (brak układu odniesienia w metadanych jest blokujący). Do ekstremów użyć GESLA i serwisów krajowych.
K2. Napełnienie Bałtyku wymaga symulacji ciągłej i kalibracji tarcia w cieśninach
• Problem. Faza 1 to „jeden sztorm”. Stan napełnienia przed zdarzeniem to 20–50 cm (październik 2023), a skala czasowa wymiany przez cieśniny to tygodnie. Przebieg zdarzeniowy bez co najmniej 1–2 miesięcy rozbiegu zgubi tę składową, a kalibracja oporu wiatru skompensuje ją fałszywie.
• Dla niskich częstotliwości głównym parametrem nie jest opór wiatru, tylko szorstkość dna i geometria cieśnin (przepływ kontrolowany tarciem, ΔH ~ K·Q|Q|).
• Rekomendacja.
    ◦ Faza 1 jako ciągły rok z rozbiegiem.
    ◦ Kalibracja dwuetapowa: najpierw tarcie w cieśninach na sygnale dolnoprzepustowym (ponad 10 dni) w Landsort Norra jako wskaźniku objętości, na różnicy poziomów Hornbæk–Gedser i podziale przepływu Sund/Bełty (ok. 30/70); dopiero potem opór wiatru na szczytach.
    ◦ Sprawdzić GTSM na Tregde, Hirtshals i Skagen w paśmie niskich częstotliwości. GTSM jest barotropowy, bez sygnału sterycznego i prądu przybrzeżnego Norwegii, a poziom w Kattegacie steruje objętością Bałtyku. W razie potrzeby skorygować granicę dolnoprzepustową resztą z tych mareografów.
K3. Korekta wiatru dopasowaniem kwantyli: w tej postaci odradzana
• Nieidentyfikowalność. Naprężenie ~ Cd·U². Skala prędkości o 5% i Cd o 10% dają ten sam efekt, więc korekta wiatru i kalibracja oporu kompensują się nawzajem.
• Dane. Stacji morskich jest kilkanaście, latarnie mierzą na 20–40 m i wymagają redukcji do 10 m. Podział na sektory i pory roku zostawia w ogonie rozkładu pojedyncze obserwacje, a właśnie ogon ma znaczenie.
• Fizyka. Dopasowanie kwantyli poprawia rozkład, a nie strukturę i tor konkretnego niżu. Rozciąganie współczynników ze stacji na akwen jest arbitralne. Skaterometry przy brzegu (pas 15–25 km) mają maskę lądu, czyli zawodzą tam, gdzie błąd reanalizy jest największy.
• Rekomendacja. Pierwsze przejście fazy 2 bez korekty wiatru. Opór (Charnock) traktować jako parametr efektywny dla danego wymuszenia; GTSM robi to samo z ERA5 przy podwyższonym Charnocku. Policzyć dwa warianty wymuszenia (ERA5 i CERRA) jako miniensembl; Lorenz i Gräwe (2023) pokazali, że rozrzut między wymuszeniami jest dominującą niepewnością hindcastów Bałtyku. Korektę wprowadzać dopiero przy wyraźnej strukturze kierunkowej reszt, jako prostą funkcję prędkości sprawdzoną na niezależnych danych.
• Skutek uboczny. Godzinowy wiatr w Obserwatorze przestaje blokować fazę 2.
K4. Fale: brak wave setup w kontrakcie dla SFINCS
• Koga da poziom spokojnej wody. Mareografy stoją w portach i też nie widzą setupu, więc kalibracja jest spójna. Na otwartym brzegu wydmowym setup w silnym sztormie to rząd 10–40 cm, a tabela zagnieżdżania przekazuje do SFINCS tylko poziom.
• Rekomendacja. Dopisać fale (Hs, Tp, kierunek) do kontraktu SFINCS i liczyć setup w modelu potomnym (SnapWave) albo jawnie oznaczać eksport jako „bez setupu”. Nie kompensować setupu oporem wiatru.
K5. Model potomny 3D: niespójny rodzic
• Poziom z barotropowej Kogi (CERRA) plus prądy i T/S jako średnie dobowe z reanalizy Copernicus Marine (wymuszonej ERA5) to dwa różne rozwiązania tej samej dynamiki. Średnie dobowe wycinają oscylacje inercyjne (ok. 14 h) i odpowiedź na sztorm. Narzucenie obu naraz nadokreśla granicę.
• Model 3D wytworzy własną wysokość steryczną, której barotropowy rodzic nie ma. Bez spójnego przesunięcia powstaną sztuczne prądy przy granicy.
• Rekomendacja. Z Kogi tylko poziom (albo Riemann z prędkością uśrednioną po głębokości), z Copernicus Marine tylko T/S, bez prądów dobowych. Alternatywnie wszystko z jednego rodzica. Kryterium fazy 5 jest słabe, bo model relaksuje do własnych warunków brzegowych. Modele 3D odłożyć do pierwszego konkretnego zlecenia.
3. Uwagi istotne (przed fazą 2)
• Krok czasowy – błąd merytoryczny w dokumencie. D-Flow FM liczy poziom półniejawnie; krok ogranicza Courant adwekcyjny (u·Δt/Δx), a nie prędkość fali długiej. Głęboki Rów Norweski nie jest więc ograniczeniem. Ograniczają komórki 100 m z prądem 1–2 m/s w cieśninach (Δt ok. 30–70 s).
• Rozdzielczość cieśnin. Dla 2D barotropowego 100 m to przesada: 300–500 m w Małym Bełcie i na Drogden oraz 0,5–1 km w Wielkim Bełcie zwykle wystarcza, jeśli przekroje progów są zachowane. Warto od razu mieć konfigurację szybką (ok. 100 tys. komórek) do kalibracji. Zgrubny szacunek dla pełnej siatki: 0,5–1 doby obliczeń na rok symulacji na 32 rdzeniach, czyli 3–6 tygodni na 40 lat, razy liczba iteracji kalibracji.
• Lód w kalibracji. Pominięcie lodu obciąża opór wiatru w dół, jeśli w funkcji celu są zimowe dane z Zatoki Botnickiej i Fińskiej. Minimum to maskowanie okresów lodowych na tych mareografach; lepiej redukcja naprężenia według koncentracji lodu już w fazie 2.
• Progi jakości.
    ◦ RMSE doprecyzować jako scentrowane, osobno dla regionów. Reanaliza Copernicus Marine deklaruje scentrowane RMSD 10,8 cm, więc 10 cm to poziom produktu referencyjnego. Dla modelu barotropowego na anomaliach realne jest 5–8 cm w Bałtyku właściwym.
    ◦ Błąd szczytu podać też względnie (np. 10%).
    ◦ Dodać zgodność kwantyli 99–99,9%, błąd sygnału dolnoprzepustowego w Landsort i niżówki sztormowe.
• Dobór sztormów. Styczeń 2017 i październik 2023 to ten sam typ: zachodni Bałtyk, wiatr wschodni, duże napełnienie. Potrzeba 15–30 zdarzeń różnych typów: sztormy z N–NE dla polskiego brzegu (np. październik 2009, grudzień 2013, styczeń 2019), Gudrun 2005 dla Zatoki Ryskiej i Fińskiej, zdarzenia botnickie.
• CERRA w praktyce. Analizy co 3 h, wartości godzinowe z kroków prognozy, siatka w odwzorowaniu Lamberta. Pierwotny zakres: wrzesień 1984 – czerwiec 2021; trwa dogrywanie do czasu bieżącego i rozszerzenie wstecz 1961–1984. Przed wyborem sztormu z 2023 r. sprawdzić w CDS, czy ten okres jest już dostępny.
• Statystyka ekstremów. 37–40 lat hindcastu daje poziom 100-letni z niepewnością rzędu kilkudziesięciu cm, a hindcasty na reanalizach zaniżają ogon. Rekomendacja: metoda przekroczeń progu z przedziałami ufności, korekta szczytów na mareografach, konfrontacja z długimi szeregami (Świnoujście, Kołobrzeg, Travemünde, Sztokholm) i zdarzeniem z 1872 r. Model traktować jako interpolator przestrzenny między mareografami, nie jako ich zamiennik. Rozważyć dłuższy przebieg na ERA5 1950–2024 obok CERRA.
• Scenariusze klimatyczne. Sygnał zmian wiatru sztormowego nad Bałtykiem jest w zespołach modeli słaby i nieodporny; dominuje wzrost poziomu morza i ruchy lądu. Dane GTSM dla klimatu pochodzą z innych modeli (CMIP6 HighResMIP, do 2050 r.), więc wariant B nie daje spójnej granicy. Fazę 6 zastąpić scenariuszami wzrostu poziomu morza z wypiętrzaniem lądu i testem nieliniowości; zespół CORDEX uznać za opcję badawczą.
4. Uwagi drobne
• Włączyć potencjał pływowy: jedna flaga, a poprawia pływy w Kattegacie i zachodnim Bałtyku.
• Batymetria: BSBD ma 500 m i jest stara; dla cieśnin sprawdzić duński model głębokości 50 m. EMODnet miesza układy odniesienia głębokości między krajami.
• Produkt bałtycki Copernicus Marine korzysta już z NEMO 4.x; poprawić nazwę.
• Mapy UGRID co godzinę dla 40 lat to rząd 0,5–1 TB. Lepiej gęsty rejestr punktów (co 5–10 km wzdłuż izobaty 10–20 m przy polskim brzegu) i mapy tylko dla zdarzeń.
• Punkty rejestru powinny zapisywać także prędkości, inaczej warunek Riemanna dla modelu potomnego nie ma danych co 10 min.
• Riemann liczy się z głębokością modelu potomnego, więc batymetrię w strefie granicy trzeba ujednolicić z rodzicem.
• SFINCS: nie włączać korekty barometrycznej na granicy, bo poziom z Kogi już ją zawiera. Model potomny potrzebuje tego samego wiatru i ciśnienia.
• Komenda extract ma mniejszą wartość, niż sugeruje dokument; model lokalny i tak dostaje nową siatkę. Niski priorytet.
• Zalew Wiślany: uwzględnić przekop Mierzei (śluza, brak swobodnej wymiany). Zalew Kuroński i cieśniny Zatoki Ryskiej nie są omówione.
• Licencje: dfm_tools jest na GPL, silnik D-Flow FM na licencji typu copyleft. Wywoływanie binariów z kontenera jest bezpieczne; import dfm_tools w pakiecie MIT wymaga decyzji.
• Delft-FEWS i Delft-FIAT w tabeli ekosystemu to na tym etapie szum.
5. Potencjał wykorzystania wyników
Realna wartość dodana
• Otwarty, odtwarzalny łańcuch od Bałtyku do modelu zalewowego dla polskiego brzegu, z wynikami co 10 min w gęstej sieci punktów i rozdzielczością przybrzeżną 0,5–1 km (reanaliza Copernicus Marine ma 2 km i w produkcie wieloletnim tylko średnie dobowe).
• Powodzie złożone w ujściach rzek (Odra i Zalew Szczeciński, Wisła i Żuławy, Elbląg, Parsęta, Rega, Słupia): spójne, długie szeregi poziomu morza i przepływu do analizy prawdopodobieństwa łącznego. Nisza łącząca hydrologię z morzem, słabo obsadzona w Polsce.
• Ekspertyzy i analizy wariantowe, hydrogramy sztormów projektowych dla firm projektowych, szkolenia.
• Dobry materiał na doktorat, jeśli wątek ekstremów złożonych zostanie wyeksponowany.
Do czego się nie nadadzą
• Formalne poziomy projektowe i oficjalne mapy zagrożenia od strony morza: tam obowiązują statystyki mareograficzne i metodyka administracji morskiej. Model może je uzupełniać przestrzennie, nie zastępować.
• Ostrzeżenia operacyjne, nawigacja, projektowanie na przelewanie się fal bez zwalidowanego falowania przybrzeżnego, wnioski morfodynamiczne.
Odbiór
• Administracja zapyta o zgodność z najbliższym mareografem i oficjalnym układem wysokości.
• Projektanci chcą H1% i H0,5% z naddatkiem na wzrost poziomu morza oraz kształtu fali sztormowej.
• Recenzent naukowy zapyta o nowość względem GTSM-ERA5, reanalizy Copernicus Marine i zespołu Lorenza i Gräwego; „kolejny barotropowy hindcast” nowością nie jest.
Jak zwiększyć wiarygodność
• Tabela porównawcza Koga / GTSM-ERA5 / Copernicus Marine na tych samych mareografach i sztormach, w każdym raporcie walidacji.
• Dwa wymuszenia i jawna niepewność.
• Wydania z DOI (Zenodo) i artykuł o danych lub metodzie.
6. Proponowane zmiany w planie faz
1.  Faza 0. Dodać punkt odniesienia: pobrać GTSM-ERA5 i reanalizę Copernicus Marine w punktach mareografów i policzyć te same miary. Równolegle zacząć porządkowanie układów odniesienia mareografów.
2.  Zagnieżdżanie pilotażowe wcześniej. HydroMT-SFINCS obsługuje GTSM, więc pierwszy model potomny można zbudować na GTSM jeszcze przed Kogą. Wybrać miejsce z mareografami wewnątrz domeny: Zalew Szczeciński (Trzebież, Szczecin) nadaje się lepiej niż Żuławy. Koga potem podmienia źródło.
3.  Faza 1. Ciągły rok na siatce zgrubnej (ERA5), z testami pływów, napełnienia i przepływu przez cieśniny.
4.  Faza 2. Kalibracja dwuetapowa (K2), maska lodu, ERA5 i CERRA bez korekty wiatru, hindcast, raport z punktem odniesienia.
5.  Fale. Najpierw sprawdzić, czy bałtycka reanaliza falowa Copernicus Marine wystarcza jako źródło parametrów i punkt odniesienia. Własny regionalny SWAN tylko wtedy, gdy potrzebne są widma.
6.  Ekstrema i prawdopodobieństwo łączne przesunąć przed 3D. Scenariusze ograniczyć do wzrostu poziomu morza.
7.  Odłożyć bez terminu: lokalne 3D, extract, wariant C, zespół EURO-CORDEX, FEWS, FIAT.
Wykonalność. Fazy 0–2 zrobione rzetelnie to dla jednej osoby pracującej częściowo 12–18 miesięcy (ocena recenzenta). Najwięcej czasu pochłoną dane (układy mareografów, kontrola jakości), nie kod. Ścisła zależność od Obserwatora jest ryzykiem harmonogramu; na start warto dopuścić bezpośrednie użycie GESLA i serwisów krajowych.
7. Źródła i stopień weryfikacji
Sprawdzone przez recenzenta w sieci (grudzień 2026):
• GTSM-ERA5: okres 1950–2024, krok 10 min, model barotropowy, dostęp przez CDS; zestaw z projekcjami CMIP6 HighResMIP do 2050 r. – ESSD 2026, CDS. Rozdzielczość przybrzeżna 1,25 km w Europie – Muis i in. 2020.
• CERRA: 5,5 km, wrzesień 1984 – czerwiec 2021 w pierwotnym wydaniu, analizy co 3 h, kontynuacja i rozszerzenie wstecz w toku – C3S, CDS, EMS2025. Nie potwierdzono, do którego miesiąca sięga dziś zasób w CDS.
• Reanaliza bałtycka Copernicus Marine: od 1993 r., 2 km, 56 warstw, zbiory dobowe, miesięczne i roczne, statyczny plik MDT; scentrowane RMSD poziomu 10,8 cm; wymuszenie ERA5 – opis produktu, zbiory, QUID. Produkt prognostyczny ma poziom co 15 min – opis.
• BSCD2000: zero zgodne z NAP, oparcie na EVRS i ETRS89, epoka wypiętrzania 2000.0, polska realizacja PL-EVRF2007-NH – IHR 2020, nota o siatce transformacji.
• Sztormy 2017, 2019, 2023: napełnienie 20–50 cm przed październikiem 2023, szczyt do 2,27 m, „cichy” sztorm 2017 – Groll i in. 2025, NHESS 2024. Zespół 13 hindcastów GETM 1979–2018 – Lorenz i Gräwe 2023.
• Kod silników Delft3D FM jest publiczny – GitHub Deltares/Delft3D; typu licencji nie potwierdzono.
Z pamięci recenzenta, do sprawdzenia przed użyciem: ograniczenie kroku w D-Flow FM przez Courant adwekcyjny; obsługa lodu; wartości liczbowe (różnica średniego poziomu względem NAP, tempo wypiętrzania, podział przepływu Sund/Bełty, wielkość setupu, czas obliczeń); wartość Charnocka w GTSM; godzinowe zmienne w EURO-CORDEX; bałtycka reanaliza falowa Copernicus Marine; duński model głębokości 50 m; rozdzielczość BSBD; obsługa GTSM w HydroMT-SFINCS; licencja dfm_tools; daty sztormów poza 2017, 2019 i 2023; praktyka polskich map zagrożenia od strony morza; słaby sygnał zmian wiatru w projekcjach dla Bałtyku.
Ponowna weryfikacja (rev. 77)
Werdykt: tak, z poprawkami – dokument może być punktem startowym repozytorium. Weryfikacja z 9 grudnia 2026 r., ten sam recenzent (Fable), pełna treść głównej karty.
Status uwag z pierwszej recenzji
Uwaga
Status
Komentarz
K1 układ wysokościowy i średni poziom
uwzględniona
GESLA nie daje dowiązań niwelacyjnych (są w serwisach krajowych i PSMSL); warstwa średniego poziomu zaplanowana na fazę 3, a pilotaż w fazie 1 już potrzebuje poziomu bezwzględnego
K2 napełnianie, kalibracja dwuetapowa
uwzględniona
etapy nie są w pełni niezależne (patrz niżej)
K3 korekta kwantylowa wiatru
uwzględniona
—
K4 wave setup
uwzględniona
—
K5 rodzic dla 3D
częściowo
nierozwiązana różnica wysokości sterycznej między 3D a barotropowym rodzicem
Krok czasowy
uwzględniona
—
Rozdzielczość cieśnin, siatka szybka
uwzględniona
tarcie z siatki szybkiej nie przenosi się samo na dokładną; zapisać to
Lód
częściowo
hindcast w zimach lodowych zawyży spiętrzenia na północy; flaga jakości na tych mareografach
Progi jakości, zbiór sztormów
uwzględniona
—
CERRA w praktyce
uwzględniona
zakres lat do sprawdzenia w fazie 0
Ekstrema, model jako interpolator
uwzględniona
—
Scenariusze klimatyczne
uwzględniona
—
Punkt odniesienia GTSM / CMEMS
częściowo
reanaliza CMEMS ma w katalogu tylko średnie dobowe
Uwagi drobne
uwzględnione
—
Nowe błędy i niespójności
1.  Warunek od strony morza. „Riemann, sam poziom tylko na próbach” to nadkorekta. Przy spiętrzeniach produktem jest poziom bezwzględny, a granica słabo odbijająca pozwala mu dryfować względem rodzica. Standard: poziom wody od strony morza i Neumann na bokach; Riemann jako opcja przy problemach z odbiciem. Zestaw „Riemann od morza + Neumann na bokach” niczego nie przypina.
2.  Domeny cieśnin. Przepływ przez cieśniny napiędza różnica poziomów między końcami, więc zdanie o wycięciu Sundu jest prawdziwe tylko przy warunku poziomu wody na obu końcach.
3.  Bełty: próg Darss poza domeną, a kryterium i stacje walidacyjne dotyczą progu Darss i Basenu Arkońskiego. Przepływ dwukierunkowy występuje podczas wlewów także w Zatoce Meklemburskiej.
4.  Punkt odniesienia. Reanaliza CMEMS ma tylko zbiory dobowe, miesięczne i roczne; szczytów i godzinowego RMSE nie da się na niej policzyć. Dla szczytów punktem odniesienia jest GTSM-ERA5.
5.  Kalibracja etap 1 nie jest niezależna od oporu wiatru. Tarcie w cieśninach lepiej kalibrować na relacji przepływ–różnica poziomów (przepływ z dV/dt w Landsort minus dopływ rzeczny), a etapy powtórzyć co najmniej raz.
6.  „Jeden zestaw parametrów” kontra opór wiatru osobno dla każdego wymuszenia. Doprecyzować: wspólne tarcie, opór wiatru osobny dla każdego wymuszenia.
7.  Zalew Szczeciński: brak Piany (Peenestrom) jako trzeciego ujścia; pilotaż i rejestr punktów muszą ją mieć.
8.  Podział pionowy. Przy 2–3 warstwach sigma próg Drogden dostaje tylko 2–3 warstwy. Prościej: 8–10 warstw sigma do poziomu ok. −8…−10 m, bez pliku z podziałem zmiennym w przestrzeni.
9.  Pozostałości starej wersji. Rola „punkt startowy modeli lokalnych” w celu, choć extract jest odłożony; DIMR opisany jako sprzęganie online z falami.
10.  Liczby „według recenzenta” (podział 30/70, czas obliczeń, 12–18 miesięcy) są szacunkami z pamięci i trzeba je zastąpić literaturą i własnym pomiarem wydajności.
Ocena nowych części
Łańcuch zagrożenia. Poprawny i kompletny. Uwagi:
• EurOtop wymaga Hm0 i Tm-1,0 u podstawy budowli, nie Tp.
• Dla XBeach wąskim gardłem jest profil przed sztormem (pomiary brzegu, LiDAR).
• SFINCS z SnapWave liczy setup przy komórkach rzędu 10–20 m w strefie przyboju (siatka quadtree); sprawdzić obsługę w HydroMT-SFINCS.
• Kopuły: dla Odry zależność jest słaba i opóźniona (zalew filtruje sygnał), dla małych rzek pomorskich silniejsza. Zdefiniować okno opóźnienia i rozważyć symulację ciągłą.
• Brak klifów w typologii warto uzasadnić.
Przekazanie danych i pozorne przepływy. Diagnoza trafna. Dodatkowo:
• Zamiast dodawać linie granic przed każdym przebiegiem, zapisać stałą „kurtynę” punktów co komórkę Kogi wzdłuż izobaty 15–20 m na całym polskim brzegu. Hindcast staje się wtedy źródłem warunków dla dowolnego modelu potomnego bez powtórki obliczeń.
• Wygaszanie wiatru przy granicy usunąć; lepiej przesunąć granicę.
Podział pionowy 3D. Zasady poprawne; nazwy parametrów MDU i nudging T/S w D-Flow FM potwierdzić w aktualnej instrukcji.
Domeny Sundu i Bełtów. Propozycja jednej domeny strefy przejściowej: od Kattegatu do Basenu Arkońskiego (linia Rugia–Skania), z Sundem w środku. Znika granica w Helsingør, próg Darss i stacje walidacyjne trafiają do wnętrza, podział przepływu liczy sam model. Sund zostaje jako tani test metody. Etap 3D nie służy celowi (zagrożenie polskiego brzegu), więc lepiej przenieść go do osobnego dokumentu jako linię badawczą.
Plan faz
• Faza 1: dodać lokalne zakotwiczenie poziomu GTSM (mareograf w Świnoujściu) i Pianę; przed zatwierdzeniem sprawdzić godzinowe archiwa poziomów w Trzebieży i Szczecinie oraz batymetrię niemieckiej części zalewu.
• Faza 3: wybrać jedno kryterium: polski brzeg albo cały Bałtyk.
• Faza 4 jest za duża: 4a Koga w pilotażu i cofka, 4b fale i setup, 4c XBeach.
• Kryterium fazy 4: dopuścić znaki wielkiej wody i zobrazowania radarowe, bo udokumentowanych zasięgów zalewów morskich jest mało.
• Czas: dla faz 0–3 w obecnym kształcie realniej 18–24 miesiące pracy częściowej (szacunek recenzenta).
Poprawki przed fazą 0
[x] Domyślny warunek od strony morza: poziom wody (Riemann jako opcja), także w domenach cieśnin; usunąć sprzeczność z Neumannem.
[x] Punkt odniesienia: CMEMS tylko dla średnich dobowych, GTSM-ERA5 dla szczytów; poprawić źródło dowiązań niwelacyjnych.
[x] Piana i lokalne zakotwiczenie poziomu w fazie 1; sprawdzić dostępność danych pilotażu.
[ ] Część 3D do osobnego dokumentu; poprawić domenę (Darss w środku, Sund w domenie) i liczbę warstw sigma.
    Stan: część 3D przeniesiona do karty „Modele 3D (linia badawcza)”, liczba warstw sigma poprawiona (8–10 do ok. −8…−10 m), warunek poziomu wody na obu końcach domen cieśnin. Domena Bełtów zapisana jako otwarta decyzja: wariant A autora albo wariant B recenzenta.
[x] Usunąć pozostałości (rola extract, DIMR online), doprecyzować „jeden zestaw parametrów”, zastąpić liczby „według recenzenta” źródłami.
Źródła i stopień weryfikacji
Sprawdzone przez recenzenta: zbiory reanalizy bałtyckiej CMEMS (katalog), GTSM-ERA5 1950–2024 co 10 min (ESSD 2026), setup z SnapWave w SFINCS (dokumentacja SFINCS, GMD 2025).
Z pamięci recenzenta, do sprawdzenia: sposób zadawania Riemanna i Neumanna w D-Flow FM, zachowanie z-sigma w płytkiej wodzie, nazwy parametrów MDU, nudging T/S, udziały ujść Zalewu Szczecińskiego, wymóg quadtree dla SnapWave, wymagania EurOtop, dostępność archiwów IMGW, szacunki kosztu obliczeń i czasu pracy.
