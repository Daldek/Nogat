The author's card, pasted in the session of 2026-12-09; kept verbatim below the line as the source of [`../2026-12-09-koga.md`](../2026-12-09-koga.md). The plan, not this card, is what the steps follow; its section „Corrections to the card” lists what the checks of 2026-12-09 changed.

---

# Koga – regionalny model hydrodynamiczny Bałtyku (D-Flow FM)

9 grudnia 2026 · Piotr de Bever

## Cel i zakres

Koga to regionalny model hydrodynamiczny całego Bałtyku w D-Flow FM. Liczy poziom morza i przepływ uśredniony po głębokości (2D), a w osobnym module falowanie. Ma dwie role:

1. **Źródło warunków brzegowych** dla modeli szczegółowych: SWAN, SFINCS, XBeach, modeli zalewów, modeli rzecznych (cofka) i lokalnych modeli D-Flow FM.
2. **Pierwsze ogniwo łańcucha zagrożenia od strony morza** dla polskiego wybrzeża (sekcja „Zagrożenie od strony morza”).

Wycinanie z Kogi gotowych zalążków modeli lokalnych (komenda `extract`) jest odłożone.

Koga **nie jest**:

- systemem prognoz operacyjnych (przynajmniej na start),
- modelem 3D z uwarstwieniem gęstości dla całego Bałtyku; prądy 3D liczą modele lokalne z warunkami z reanalizy Copernicus Marine,
- modelem morfodynamicznym; zmiany dna to rola XBeach i modeli lokalnych.

Docelowe zastosowanie to ocena zagrożenia od strony morza dla całego polskiego wybrzeża: sztormy, falowanie, poziom morza i cofka w rzekach. Koga jest pierwszym ogniwem tego łańcucha i pozostaje modelem morza; pozostałe ogniwa opisuje sekcja „Zagrożenie od strony morza”.

Wartość dodana względem istniejących produktów (GTSM-ERA5, reanaliza Copernicus Marine):

- otwarty, odtwarzalny łańcuch od całego Bałtyku do modeli zalewowych polskiego brzegu,
- wyniki co 10 minut w gęstej sieci punktów przy brzegu i rozdzielczość przybrzeżna 0,5–1 km,
- spójne szeregi poziomu morza i przepływów do analizy powodzi złożonych w ujściach rzek.

Każdy raport walidacji porównuje Kogę na tych samych mareografach z GTSM-ERA5 (poziomy godzinowe i szczyty sztormowe) oraz z reanalizą Copernicus Marine (tylko średnie dobowe, bo tylko takie zbiory są w jej katalogu). Wyniki uzupełniają oficjalne mapy zagrożenia od strony morza i statystyki mareograficzne, a nie zastępują ich.

Konwencje repozytorium są takie same jak w Nogacie: kod i opisy w kodzie po angielsku, README i dokumentacja po polsku, docstringi w stylu NumPy, licencja MIT, `pyproject.toml` zgodny z PEP 639.

## Zagrożenie od strony morza

Zagrożenie dla całego wybrzeża powstaje w łańcuchu modeli, w którym Koga daje poziom spokojnej wody, a modele lokalne dokładają fale, zalew lądu, wydmy, zalewy i cofkę. Łańcuch zagrożenia to osobna warstwa nad Kogą, a nie część jej repozytorium.

| Składowa | Model | Dane z Kogi | Wynik |
| --- | --- | --- | --- |
| Poziom spokojnej wody | Koga (D-Flow FM 2D) | — | szeregi co 10 min w kurtynie i punktach analitycznych |
| Fale przy brzegu | reanaliza falowa Copernicus Marine albo regionalny SWAN; lokalnie SWAN | poziom wody, wiatr | Hm0, Tp, Tm-1,0 i kierunek przy brzegu |
| Spiętrzenie falowe i zalew lądu | SFINCS z SnapWave na siatce quadtree (komórki rzędu 10–20 m w strefie przyboju; obsługę sprawdzić w HydroMT-SFINCS) | poziom wody, fale | zasięg i głębokość zalewu |
| Przelewanie przez umocnienia | wzory EurOtop, w razie potrzeby SWASH | poziom wody, Hm0 i Tm-1,0 u podstawy budowli | wydatek przelewu |
| Erozja i przerwanie wydm | XBeach, z profilem przed sztormem z pomiarów brzegu albo lidaru | poziom wody, widma fal | profil po sztormie, ryzyko przerwania |
| Zalewy Szczeciński i Wiślany | lokalny D-Flow FM 2D | poziom wody przed cieśninami, wiatr i ciśnienie | poziom w zalewach |
| Cofka w rzekach | HEC-RAS albo D-Flow FM 1D2D | poziom w ujściu albo w zalewie | zasięg cofki, poziomy w korycie |
| Prawdopodobieństwo łączne | statystyka (kopuły) albo symulacja ciągła | szeregi poziomu morza i przepływu | poziomy o zadanym prawdopodobieństwie |

**Typy odcinków brzegu.** Wybrzeże dzieli się na odcinki według tego, które ogniwa są potrzebne:

- wydmowe (np. Mierzeja Helska, Mierzeja Wiślana, odcinek Świnoujście–Dziwnów): poziom, fale i XBeach,
- niziny za wałami i umocnieniami (np. Żuławy): SFINCS ze scenariuszami przerwania lub przelania,
- ujścia rzek i porty: cofka i prawdopodobieństwo łączne,
- zalewy: modele zalewów, a za nimi cofka na Odrze do Szczecina oraz na rzekach Żuław,
- klifowe: tylko poziom i fale; erozja klifów jest poza zakresem, bo wymaga innych metod niż zalew.

**Cofka.** Na Odrze cofkę do Szczecina steruje poziom Zalewu Szczecińskiego, a na Elblągu i rzekach Żuław poziom Zalewu Wiślanego. Ponieważ zalewy są poza Kogą, ich modele potomne są w tym łańcuchu obowiązkowe. Zalew Szczeciński ma trzy ujścia do morza: Świnę, Dziwnę i Pianę (Peenestrom); model zalewu musi mieć wszystkie trzy. Rzeki uchodzące wprost do morza dostają warunek z rejestru punktów Kogi.

**Statystyka.** Model służy jako interpolator przestrzenny między mareografami, a nie ich zamiennik. Poziomy o zadanym prawdopodobieństwie wyznacza się na mareografach (metoda przekroczeń progu z przedziałami ufności i konfrontacja z długimi szeregami), a model przenosi je wzdłuż brzegu i do ujść. Hindcast na reanalizach zaniża ogon rozkładu, więc szczyty koryguje się na mareografach.

**Prawdopodobieństwo łączne.** Zależność między poziomem morza a przepływem rzeki różni się między ujściami. Na Odrze jest słaba i opóźniona, bo zalew filtruje sygnał i liczy się czas trwania spiętrzenia; na małych rzekach pomorskich jest silniejsza. Dlatego dla każdego ujścia trzeba zdefiniować okno opóźnienia, a tam, gdzie kopuły na szczytach nie oddają tej zależności, użyć symulacji ciągłej.

**Odbiorcy.** Administracja oczekuje zgodności z najbliższym mareografem i oficjalnym układem wysokości. Projektanci oczekują poziomów o prawdopodobieństwie 1% i 0,5% z naddatkiem na wzrost poziomu morza oraz kształtu fali sztormowej.

## Miejsce w ekosystemie

Koga to osobne repozytorium w ekosystemie Nogat, zbudowane od początku na narzędziach Deltares. Całą pracę wykonuje kod w Pythonie, więc płatny interfejs graficzny Delft3D FM Suite nie jest potrzebny. Format wymiany to NetCDF zgodny z konwencjami CF i UGRID, czyli ten sam, którego używają narzędzia Delft.

| Narzędzie | Rola w Kodze |
| --- | --- |
| D-Flow FM (Delft3D FM, kod otwarty) | silnik hydrodynamiczny 2D/3D na siatce niestrukturalnej |
| DIMR | uruchamianie D-Flow FM; sprzęganie online z falami nie jest planowane |
| SWAN / D-Waves | falowanie regionalne i lokalne |
| HYDROLIB-core | odczyt i zapis plików modelu (`.mdu`, `.ext`, `.bc`, `.pli`) w Pythonie |
| MeshKernel | generowanie i zagęszczanie siatki niestrukturalnej |
| dfm\_tools | pobieranie danych (ERA5, Copernicus Marine), interpolacja do `.bc`, analiza wyników |
| xugrid | praca na wynikach mapowych UGRID w xarray |
| HydroMT + HydroMT-SFINCS | budowa modeli SFINCS z warunkami z Kogi |
| XBeach | erozja wydm w wybranych miejscach |
| Delft-FIAT | straty na podstawie map zalewu (odłożone) |
| Delft-FEWS | ewentualny tryb operacyjny (odłożone) |

Z Nogatem Koga dzieli standardy: strukturę pakietu, licencję, konwencje nazewnictwa i wpis w rejestrze projektów.

Dane pochodzą z narzędzi ekosystemu, a nie z osobnych modułów pobierania w Kodze:

- **Obserwator** dostarcza wszystkie dane obserwacyjne: przepływy rzek w zlewisku Bałtyku, obserwacje meteorologiczne i poziom morza na mareografach.
- **Kartograf** dostarcza dane przestrzenne stałe albo wolnozmienne: batymetrię, linię brzegową i granice zlewni. Pola z modeli zmienne w czasie (reanalizy, GTSM, Copernicus Marine) pobiera sama Koga w module fields/.

Koga zawiera tylko cienkie adaptery do tych narzędzi. Brakujące źródło dodaje się do Obserwatora albo Kartografa, a nie do Kogi, więc skorzystają z niego także inne projekty.

## Domena i granica zachodnia

Przyjęto na start granicę otwartą w zachodnim Skagerraku (wariant B), z poziomem wody z modelu GTSM. Cieśniny Duńskie leżą wtedy daleko od granicy, a dane graniczne pochodzą z modelu Deltares opartego na tym samym silniku. Na wschód i północ domena obejmuje cały Bałtyk z Zatokami Botnicką, Fińską i Ryską.

| Wariant | Granica zachodnia | Warunek na granicy | Zalety | Wady |
| --- | --- | --- | --- | --- |
| A | północny Kattegat (Skagen – Göteborg) | poziom wody z modelu zewnętrznego | najmniejsza domena | granica tuż przed cieśninami; jej błędy wchodzą wprost w wymianę wody z Bałtykiem |
| B (start) | zachodni Skagerrak (okolice linii Hanstholm – Lindesnes) | pływ i spiętrzenie z GTSM | cieśniny daleko od granicy; spójny ekosystem Deltares | zależność od jakości GTSM; inne wymuszenie wiatrowe niż w Kodze |
| C (do rozważenia później) | Morze Północne (Kanał La Manche, linia Szkocja – Norwegia) | tylko pływy i efekt barometryczny (np. FES2014) | spiętrzenia z Morza Północnego liczone w modelu; pełna kontrola w scenariuszach klimatycznych | większa domena, istotne pływy, więcej kalibracji |

Mały i Wielki Bełt oraz Sund są obowiązkowe w każdym wariancie. Przez nie Bałtyk się „napełnia” przed sztormami, więc wymagają najgęstszej siatki w całym modelu i dokładnej batymetrii progów (Drogden w Sundzie, Darss w zachodnim Bałtyku).

Zasada projektowa: położenie granicy jest parametrem konfiguracji, a nie elementem zaszytym w kodzie. Dzięki temu przejście z wariantu B na C nie wymaga przebudowy repozytorium.

## Fizyka i konfiguracja

Koga to model 2D barotropowy (bez różnic gęstości) w układzie sferycznym, wymuszany wiatrem i ciśnieniem. Model 3D z uwarstwieniem powstaje tylko lokalnie, w modelach potomnych.

- **Tryb obliczeń.** 2D uśredniony po głębokości. Temperatura i zasolenie w ewentualnych modelach 3D pochodzą z Copernicus Marine.
- **Układ współrzędnych.** Sferyczny (WGS84): jedna siatka dla całego akwenu i parametr Coriolisa zmienny z szerokością. Modele potomne pracują w układach metrycznych (UTM 33N/34N na morzu, PL-1992 na lądzie).
- **Wymuszenie.** Wiatr na 10 m i ciśnienie na poziomie morza, w dwóch wariantach: ERA5 i CERRA. Para wariantów działa jak mały zespół i pokazuje niepewność wynikającą z wymuszenia, która w hindcastach Bałtyku dominuje.
- **Parametry kalibracji.** Najpierw szorstkość dna i geometria cieśnin, które sterują napełnianiem Bałtyku (przepływ kontrolowany tarciem). Dopiero potem opór wiatru (np. Charnock), traktowany jako parametr efektywny dla danego wymuszenia: tarcie dna jest wspólne dla obu wariantów wymuszenia, a opór wiatru kalibruje się osobno dla każdego z nich.
- **Pływy.** Wchodzą przez granicę zachodnią (z GTSM). Potencjał pływowy wewnątrz domeny jest włączony, bo poprawia pływy w Kattegacie i zachodnim Bałtyku.
- **Granica a niskie częstotliwości.** GTSM jest barotropowy i nie ma sygnału sterycznego, a poziom w Kattegacie steruje objętością Bałtyku. Sygnał dolnoprzepustowy GTSM sprawdza się na mareografach Tregde, Hirtshals i Skagen i w razie potrzeby koryguje resztą z tych mareografów.
- **Rzeki.** Główne dopływy jako źródła punktowe (Newa, Wisła, Odra, Dźwina, Niemen, Göta älv i inne). Na ekstrema w 2D wpływają słabo, ale domykają bilans wody w długich symulacjach.
- **Lód.** Model go nie liczy. W kalibracji okresy lodowe na mareografach Zatoki Botnickiej i Fińskiej są maskowane, bo inaczej zaniżają opór wiatru. Redukcja naprężenia wiatru według koncentracji lodu jest do rozważenia przy kalibracji. W zimach lodowych wyniki na mareografach Zatoki Botnickiej i Fińskiej dostają flagę jakości, bo model bez lodu zawyża tam spiętrzenia.
- **Średni poziom i układ wysokościowy.** Zero modelu barotropowego jest umowne, a zero BSCD2000 to NAP, nie średni poziom morza. Wynik ma więc dwie części: anomalię względem średniego poziomu modelu oraz osobną, wersjonowaną warstwę „średni poziom w BSCD2000 dla epoki X”. Warstwę kotwiczy się na mareografach z niwelacyjnie dowiązanym zerem (SMHI w RH2000, FMI w N2000, mareografy niemieckie w NHN, IMGW w PL-EVRF2007-NH), a MDT z Copernicus Marine służy tylko do interpolacji między nimi. Dowiązania niwelacyjne pochodzą z serwisów krajowych i PSMSL; GESLA dostarcza długich szeregów, ale nie dowiązań. Pilotaż w fazie 1 potrzebuje poziomu bezwzględnego wcześniej niż cała warstwa, więc tam stosuje się lokalne zakotwiczenie na mareografie w Świnoujściu. Trend poziomu morza i ruchy lądu są uwzględniane jawnie, bo BSCD2000 ma epokę 2000.0, a hindcast trendu nie zawiera.
- **Czas.** Wszystko w UTC, bez wyjątków.
- **Falowanie.** Najpierw sprawdzenie, czy bałtycka reanaliza falowa Copernicus Marine wystarcza jako źródło parametrów fal. Własny regionalny SWAN tylko wtedy, gdy potrzebne są widma.
- **Krok czasowy.** D-Flow FM liczy poziom wody półniejawnie, więc krok ogranicza warunek Couranta dla prędkości przepływu, a nie dla fali długiej. Ograniczają go małe komórki z silnym prądem w cieśninach, a nie głęboka woda.

**Prędkości z Kogi.** Są barotropowe i uśrednione po głębokości. W cieśninach i głębokich basenach przepływ jest dwuwarstwowy (wysłodzona woda przy powierzchni na zewnątrz, słona przy dnie do środka), którego model 2D nie oddaje. Prędkości są tam wiarygodne jako transport objętości, a nie jako prędkości przy dnie czy przy powierzchni. Porównania z ADCP dotyczą wyłącznie prędkości uśrednionej po głębokości.

## Siatka i batymetria

Siatka niestrukturalna, generowana skryptem z konfiguracji, z największym zagęszczeniem w cieśninach. Powstają dwie konfiguracje: szybka (ok. 100 tys. komórek) do kalibracji i symulacji wieloletniej oraz dokładna do pojedynczych zdarzeń. Czas obliczeń mierzy się w fazie 2 na obu konfiguracjach. Tarcie skalibrowane na siatce szybkiej nie przenosi się samo na dokładną: przed użyciem siatki dokładnej trzeba je sprawdzić i w razie potrzeby skorygować.

| Strefa | Rozdzielczość | Uwagi |
| --- | --- | --- |
| Skagerrak (w wariancie C także Morze Północne) | 5–10 km | zgrubna siatka wystarcza |
| Kattegat | 2–3 km | przejście do cieśnin |
| Mały i Wielki Bełt, Sund | 300–500 m (Mały Bełt, Drogden), 0,5–1 km (Wielki Bełt) | w modelu 2D ważniejsze od rozdzielczości jest zachowanie przekrojów progów Drogden i Darss |
| Otwarty Bałtyk | 5–10 km | gdzie nie ma brzegów ani płycizn |
| Pas przybrzeżny (ok. 10–20 km od brzegu) | 0,5–1 km | wzdłuż całego wybrzeża, gęściej przy polskim brzegu |
| Zalewy Wiślany i Szczeciński | poza modelem | wyjścia Cieśniny Pilawskiej, Świny, Dziwny i Piany (Peenestrom) zamknięte linią brzegu; zalewy liczą modele potomne z warunkami z Kogi |

- **Generowanie.** MeshKernel: siatka trójkątna lub mieszana, zagęszczana według poligonów i głębokości (np. kryterium prędkości fali długiej). Obowiązkowa kontrola ortogonalności i gładkości, bo D-Flow FM jest na nie wrażliwy.
- **Batymetria.** EMODnet Bathymetry (ok. 115 m); Baltic Sea Bathymetry Database ma tylko ok. 500 m i służy pomocniczo. Dla cieśnin sprawdzić duński model głębokości o rozdzielczości ok. 50 m. EMODnet miesza układy odniesienia głębokości między krajami, więc trzeba je ujednolicić.
- **Linia brzegowa.** EMODnet albo OpenStreetMap, uproszczona do rozdzielczości danej strefy.
- **Odtwarzalność.** Ta sama konfiguracja daje tę samą siatkę. Każda wersja siatki ma identyfikator zapisywany w metadanych wyników.

## Dane wejściowe

Obserwacje pochodzą z Obserwatora, a dane przestrzenne z Kartografa. Koga pobiera bezpośrednio tylko pola modelowe: reanalizy atmosferyczne, GTSM i produkty Copernicus Marine. Największy wpływ na jakość wyników ma wiatr.

| Dane | Źródło pierwotne | Dostęp | Zastosowanie | Uwagi |
| --- | --- | --- | --- | --- |
| Batymetria | EMODnet Bathymetry; dla cieśnin duński model głębokości | Kartograf | siatka | ujednolicić układy odniesienia głębokości |
| Linia brzegowa | EMODnet, OpenStreetMap | Kartograf | granice siatki | upraszczać według strefy |
| Granice zlewni | np. HydroBASINS, CAMELS-PL | Kartograf | przeliczenie przepływów na ujścia | całe zlewisko Bałtyku |
| Przepływy rzek | służby hydrologiczne krajów zlewiska | Obserwator | źródła punktowe, cofka | wodowskazy leżą powyżej ujść |
| Poziom morza | mareografy: dowiązania niwelacyjne z serwisów krajowych i PSMSL, długie szeregi z GESLA, bieżące dane z platform Copernicus Marine | Obserwator | kalibracja, walidacja, kotwiczenie średniego poziomu | układy odniesienia są warunkiem użycia |
| Obserwacje meteorologiczne | służby meteorologiczne, platformy morskie | Obserwator | weryfikacja wymuszeń | tylko stacje morskie i wyspowe |
| Falowanie | boje falowe | Obserwator | walidacja fal | archiwum od 2025 r. za krótkie |
| Wiatr i ciśnienie, wariant 1 | ERA5 (ok. 31 km, od 1950 r.) | Koga | symulacja wsteczna, testy | zaniża szczyty wiatru w sztormach |
| Wiatr i ciśnienie, wariant 2 | CERRA (ok. 5,5 km) | Koga | symulacja wsteczna | analizy co 3 h, siatka Lamberta; zakres lat sprawdzić w CDS |
| Wiatr nad otwartym morzem | skaterometry satelitarne (np. ASCAT) | Koga | kontrola wymuszeń | maska lądu w pasie 15–25 km od brzegu |
| Poziom wody na granicy | GTSM-ERA5 (Copernicus Climate Data Store, 1950–2024, co 10 min) | Koga | warunek brzegowy, punkt odniesienia | pływ i spiętrzenie razem, bez sygnału sterycznego |
| Punkt odniesienia | GTSM-ERA5 i reanaliza bałtycka Copernicus Marine w punktach mareografów | Koga | porównanie w raportach walidacji | GTSM-ERA5 dla poziomów godzinowych i szczytów; reanaliza tylko średnie dobowe (scentrowane RMSD poziomu 10,8 cm); sprawdzić, czy istnieje godzinowy zbiór poziomu |
| Parametry fal | bałtycka reanaliza falowa Copernicus Marine | Koga | fale przy brzegu, punkt odniesienia | zakres i rozdzielczość do sprawdzenia |
| Temperatura, zasolenie, MDT, lód | Copernicus Marine, produkt bałtycki (NEMO 4.x) | Koga | ewentualne modele 3D, interpolacja średniego poziomu, maska lodu | pola 3D jako średnie dobowe |
| Pływy (wariant C) | FES2014 albo TPXO | Koga | warunek brzegowy | tylko przy granicy na Morzu Północnym |
| Scenariusze | IPCC AR6 (wzrost poziomu morza), modele ruchów lądu | Koga | scenariusze zagrożenia | zespół EURO-CORDEX odłożony |

### Pokrycie w Obserwatorze

Stan wersji 3.9.3 z 9 grudnia 2026 r. Obserwator już teraz wystarcza do kalibracji dynamiki poziomu morza. Do poziomów bezwzględnych brakuje mu układów odniesienia mareografów.

| Dane | Stan w Obserwatorze | Luka dla Kogi |
| --- | --- | --- |
| Poziom morza | 208 platform z poziomem morza w rejonie Bałtyku i Kattegatu (Copernicus Marine), dane godzinowe; np. Gdańsk od 2005 r. | brak układu odniesienia w metadanych; Świnoujście i Łeba z IMGW tylko od 2026 r. |
| Przepływy rzek | Polska (IMGW), Szwecja (SMHI), Finlandia (Syke) | brak Rosji (Newa), Estonii, Łotwy, Litwy, Niemiec i Danii |
| Wiatr i ciśnienie na stacjach | tylko dane dobowe; synop IMGW ma średnią dobową prędkość wiatru i ciśnienie, dobowe dane SMHI nie mają wiatru | brak godzinowego wiatru z kierunkiem; potrzebny do weryfikacji wymuszeń, ale nie blokuje kalibracji |
| Platformy morskie i boje | 49 platform z falowaniem (26 czynnych), dane od 2025 r. | wiatr nie jest pobierany, choć 44 platformy go mierzą; brak archiwum dla sztormów z 2017 i 2023 r. |

Do dodania w Obserwatorze, w kolejności ważności dla Kogi:

1. Układy odniesienia mareografów i ich dowiązania niwelacyjne (serwisy krajowe, PSMSL), potrzebne do kotwiczenia średniego poziomu w BSCD2000. To najdłuższy wątek danych w całym projekcie.
2. Wieloletnie archiwum platform morskich, obejmujące sztormy kalibracyjne.
3. Przepływy Newy, Dźwiny, Niemna i Narwy. Do tego czasu lukę wypełnia E-HYPE.
4. Godzinowy wiatr (prędkość i kierunek) oraz ciśnienie z platform Copernicus Marine i przybrzeżnych stacji synoptycznych, do weryfikacji wymuszeń.

### Dopływy rzeczne

Obserwator ma przepływy dla większości zlewiska Bałtyku, więc jest głównym źródłem dopływów. E-HYPE służy tylko do uzupełnień.

1. **Przeliczenie na ujście.** Przepływ z najniższego wodowskazu skaluje się do ujścia, np. proporcjonalnie do powierzchni zlewni z Kartografa.
2. **Zlewnie niekontrolowane.** Pas wybrzeża bez wodowskazów uzupełnia się przez analogię z sąsiednimi zlewniami albo z E-HYPE.
3. **Luki w szeregach.** Uzupełnia je klimatologia dla danego dnia roku, oznaczona flagą w metadanych.

Zalewy Wiślany i Szczeciński są poza Kogą, więc rzeki, które do nich uchodzą (m.in. Odra, Pregoła, Nogat), wchodzą do modelu w wyjściach cieśnin zalewowych do morza. Retencja zalewów i wymiana wody z morzem podczas sztormów są pominięte. Na poziomy w otwartym morzu wpływa to w niewielkim stopniu, ale poziom w samych zalewach liczą wyłącznie modele potomne.

### Wymuszenie atmosferyczne

Koga liczy hindcast na dwóch wymuszeniach (ERA5 i CERRA) bez korekty obserwacjami. Pomiary z Obserwatora służą do weryfikacji wymuszeń, a nie do ich poprawiania.

- **Dlaczego bez korekty kwantylowej.** Naprężenie wiatru zależy od Cd·U², więc skalowanie prędkości i kalibracja oporu wiatru kompensują się nawzajem. Stacji morskich jest kilkanaście, a podział na sektory i pory roku zostawia w ogonie pojedyncze obserwacje. Dopasowanie kwantyli poprawia rozkład, a nie tor konkretnego niżu.
- **Kiedy korekta.** Dopiero gdy reszty poziomu wody mają wyraźną strukturę kierunkową. Wtedy jako prosta funkcja prędkości, sprawdzona na niezależnych danych.
- **Kontrola.** Porównanie wymuszeń ze stacjami morskimi i wyspowymi (z redukcją wysokości pomiaru do 10 m) oraz ze skaterometrami nad otwartym morzem.
- **Poza zakresem.** Pełna asymilacja danych to osobny, znacznie większy projekt.

## Interfejs zagnieżdżania

Koga przekazuje dane modelom potomnym wyłącznie offline, przez pliki w formatach Delft. Modele potomne zależą od Kogi, a Koga od nich nie zależy.

```mermaid
flowchart LR
  W["Wymuszenia: ERA5 i CERRA, granica z GTSM, rzeki z Obserwatora"] --> K["Koga: D-Flow FM 2D, cały Bałtyk"]
  W --> F["Fale regionalne: reanaliza Copernicus Marine albo SWAN"]
  K -- "poziom wody i prędkość z kurtyny co 10 min" --> S["SFINCS: zalew z setupem (SnapWave)"]
  K --> D["D-Flow FM lokalny 2D"]
  K --> SL["SWAN lokalny"]
  K --> X["XBeach: erozja wydm"]
  K --> Z["Modele zalewów Szczecińskiego i Wiślanego"]
  K --> R["Modele rzeczne: cofka"]
  Z --> R
  F --> SL
  SL --> X
  SL --> S
```

Wszystkie modele lokalne dostają poziom wody z rejestru punktów Kogi. Fale idą z poziomu regionalnego przez lokalny SWAN do XBeach i do SFINCS (SnapWave).

| Model docelowy | Co dostaje z Kogi | Format | Krok czasowy |
| --- | --- | --- | --- |
| SFINCS | poziom wody w punktach granicy oraz Hs, Tp i kierunek fal dla SnapWave; eksport bez fal oznaczony jawnie jako „bez setupu” | `bnd` + `bzs` (przez HydroMT-SFINCS) | 10 min |
| SWAN lokalny | pola poziomu wody i prądów, wiatr; parametry albo widma fal z poziomu regionalnego | NetCDF, pliki wejściowe SWAN | 1 h |
| XBeach | poziom wody; widma fal z lokalnego SWAN | pliki wejściowe XBeach | 10 min (poziom), 1 h (fale) |
| Model zalewu (D-Flow FM 2D) | poziom wody przed cieśninami zalewowymi, wiatr i ciśnienie | `.pli` + `.bc` (HYDROLIB-core) | 10 min |
| Model rzeczny (cofka) | poziom wody w ujściu albo w zalewie | szereg czasowy warunku dolnego | 10 min |
| D-Flow FM 2D lokalny | poziom wody (domyślnie); warunek Riemanna tylko jako opcja przy problemach z odbiciem | `.pli` + `.bc` (HYDROLIB-core) | 10 min |
| D-Flow FM 3D lokalny (po opanowaniu 2D) | z Kogi tylko poziom; z Copernicus Marine tylko temperatura i zasolenie (szczegóły w karcie modeli 3D) | `.pli` + `.bc` | 10 min (poziom), 1 dzień (T i S) |

- **Kurtyna punktów.** Stała linia punktów obserwacyjnych D-Flow FM co komórkę Kogi wzdłuż izobaty 15–20 m na całym polskim brzegu (kilkaset punktów), plus punkty przed Cieśniną Pilawską, Świną, Dziwną i Pianą (Peenestrom) oraz w ujściach rzek. Każdy punkt zapisuje co 10 minut poziom wody i prędkość. Z kurtyny bierze się warunki dla dowolnego modelu potomnego bez powtarzania hindcastu, a granicę modelu potomnego prowadzi się wzdłuż niej.
- **Punkty analityczne.** Mareografy i inne kluczowe miejsca poza polskim brzegiem, z tym samym zapisem co 10 minut.
- **Wyniki mapowe.** Pełne pola UGRID tylko dla wybranych zdarzeń. Mapy co godzinę dla 40 lat zajęłyby według szacunku rząd 0,5–1 TB.
- **Batymetria na granicy.** Batymetrię modelu potomnego w strefie granicy ujednolica się z Kogą.
- **Wymuszenie w modelu potomnym.** Ten sam wiatr i to samo ciśnienie co w Kodze. Na granicy SFINCS korekta barometryczna jest wyłączona, bo poziom z Kogi już ją zawiera.
- **Metadane eksportu.** Każdy eksport niesie wersję Kogi, identyfikator konfiguracji i siatki, wariant wymuszenia, układ wysokościowy z epoką, informację o falach („z setupem” albo „bez setupu”) i strefę czasową (UTC).
- **Zależności opcjonalne.** Eksport do poszczególnych modeli instaluje się jako dodatki (np. `koga[sfincs]`, `koga[xbeach]`), żeby rdzeń pozostał lekki.

### Sposób przekazania danych

Poziom wody i prędkość przechodzą do modeli potomnych przez warunek brzegowy na krawędzi, a strefa relaksacji jest potrzebna tylko dla temperatury i zasolenia w modelach 3D. Zagnieżdżanie jest jednokierunkowe i offline.

| Model potomny | Krawędź od strony morza | Krawędzie boczne | Strefa relaksacji |
| --- | --- | --- | --- |
| D-Flow FM 2D | poziom wody z kurtyny Kogi (domyślnie); warunek Riemanna, podawany jako poziom fali przychodzącej, tylko jako opcja przy wyraźnych odbiciach | warunek Neumanna (spadek poziomu wzdłuż brzegu z Kogi) | nie; zamiast niej strefa przejściowa batymetrii na kilka komórek Kogi |
| D-Flow FM 3D (po opanowaniu 2D) | jak w 2D dla poziomu | jak w 2D | tak: nudging temperatury i zasolenia na kilku–kilkunastu kilometrach przy granicy |
| SFINCS | poziom wody w punktach granicy (bnd i bzs), interpolowany wzdłuż krawędzi; fale z SnapWave | zwykle zamknięte albo z tym samym poziomem | nie |
| SWAN lokalny | widma albo parametry fal na otwartej granicy | widma na bokach, jeśli są otwarte | nie; poziom i prądy z Kogi wchodzą jako pola wejściowe, nie jako warunek brzegowy |
| XBeach | poziom wody i widma fal na granicy od strony morza, z granicą pochłaniająco-generującą | warunek Neumanna | nie |
| Model zalewu | poziom wody przed cieśniną (warunek na krawędzi w cieśninie) | brzeg zamknięty | nie |
| Model rzeczny (cofka) | poziom wody jako warunek dolny | — | nie |

Dwie zasady dotyczą wszystkich modeli potomnych. Batymetria przy granicy musi być zgodna z Kogą, inaczej przepływ przez granicę się nie zgadza. Granica od strony morza powinna leżeć poza strefą łamania fal, żeby poziom z Kogi nie musiał zawierać spiętrzenia falowego.

### Pozorne przepływy przez granicę

Gdy woda w jednej części krawędzi wpływa do modelu, a obok od razu wypływa, granica jest niespójna z tym, co model potomny liczy w środku. Eksport z Kogi zapobiega temu u źródła:

1. **Gęste punkty na granicy.** Poziom z kilku punktów interpolowany liniowo daje błędny spadek wzdłuż krawędzi, a model wyrównuje go przepływem. Granica modelu potomnego biegnie wzdłuż kurtyny Kogi i dostaje punkt co komórkę Kogi.
2. **Neumann na bokach.** Na krawędziach bocznych (prostopadłych do brzegu) zadaje się spadek poziomu wzdłuż brzegu, a nie sam poziom. Sztywny poziom na bokach przy wietrze wzdłuż brzegu to najczęstsza przyczyna wpływów i wypływów obok siebie.
3. **Poziom wody od strony morza.** Poziom z Kogi przypina poziom bezwzględny modelu potomnego, a to on jest wynikiem przy spiętrzeniach. Warunek Riemanna to opcja tylko przy wyraźnych odbiciach; razem z Neumannem na bokach niczego nie przypina, więc poziom mógłby dryfować.
4. **Spójna równowaga geostroficzna.** Prąd wzdłuż brzegu wymaga spadku poziomu w poprzek; dokładnie ten spadek przenoszą gęste punkty z Kogi.
5. **To samo wymuszenie.** Ten sam wiatr, to samo ciśnienie i ta sama formuła oporu wiatru co w Kodze, bez podwójnej korekty barometrycznej.
6. **Zgodna batymetria i ten sam układ wysokościowy** w pasie przy granicy. Stała różnica poziomów odniesienia daje stały napływ albo odpływ.
7. **Granica daleko od obszaru zainteresowania**, w głębszej wodzie, poza strefą łamania fal i z dala od ujść rzek.

Wygaszania wiatru przy granicy się nie stosuje, bo zaniża lokalne spiętrzenie. Jeśli mimo zabezpieczeń przy granicy powstają pozorne prądy, granicę przesuwa się dalej od obszaru analizy, a w ostateczności zwiększa lepkość lub szorstkość w wąskim pasie przy granicy, poza obszarem analizy.

## Struktura repozytorium

Repozytorium zawiera kod i konfiguracje, a nie dane ani wyniki. Cały model powstaje z konfiguracji jednym ciągiem komend.

```
koga/
├── README.md               # po polsku
├── LICENSE                 # MIT
├── pyproject.toml          # PEP 639
├── configs/                # YAML: domena, siatka, okresy, wymuszenia, scenariusze
├── src/koga/
│   ├── config.py           # schematy i walidacja konfiguracji
│   ├── sources/            # adaptery: Obserwator (obserwacje), Kartograf (dane przestrzenne)
│   ├── fields/             # pola modelowe: ERA5/CERRA, GTSM, Copernicus Marine
│   ├── forcing/            # warianty wymuszenia (ERA5, CERRA), dopływy rzeczne na ujściach
│   ├── mesh/               # siatka (MeshKernel) i batymetria
│   ├── model/              # pliki .mdu, .ext, .bc, .pli (HYDROLIB-core)
│   ├── run/                # uruchamianie D-Flow FM i DIMR (kontener, MPI)
│   ├── nesting/            # eksport do SFINCS, SWAN, XBeach, D-Flow FM
│   ├── validation/         # mareografy, boje, miary, porównanie z GTSM-ERA5 i CMEMS
│   └── cli.py              # komendy: fetch, build, run, validate, export, extract
├── docs/                   # dokumentacja po polsku
├── notebooks/              # przykłady użycia
└── tests/
```

- **Dane poza Gitem.** Siatki, wymuszenia i wyniki trafiają do katalogu danych wskazanego w konfiguracji. Wersjonowanie przez DVC albo własne narzędzie do danych.
- **D-Flow FM jako zależność zewnętrzna.** Uruchamiany z kontenera (Docker lub Apptainer) z przypiętą wersją. Koga nie dystrybuuje binariów Deltares.
- **Odtwarzalność.** Każdy przebieg zapisuje w metadanych wyników konfigurację, wersję kodu, wersję D-Flow FM i identyfikator siatki.
- **Przypięte wersje bibliotek Deltares.** Interfejsy dfm\_tools i HYDROLIB-core zmieniają się dość szybko, więc wersje są przypięte, a aktualizacje robione świadomie.
- **Testy.** W CI testy budowania plików modelu bez uruchamiania D-Flow FM. Testy z obliczeniami lokalnie, na małym modelu testowym (np. zgrubna Zatoka Gdańska).
- **Kod.** Po angielsku, z docstringami w stylu NumPy.

## Weryfikacja i kalibracja

Koga może służyć jako źródło warunków brzegowych, gdy na mareografach polskiego brzegu jest nie gorsza od GTSM-ERA5, a na pozostałych mareografach Bałtyku nie ma błędów systematycznych. Szczyty i miary godzinowe porównuje się z GTSM-ERA5. Reanaliza Copernicus Marine ma w katalogu tylko średnie dobowe, więc służy do porównania sygnału dolnoprzepustowego i średnich. Progi poniżej są propozycją do ustalenia po pierwszych przebiegach.

Kalibracja ma dwa etapy:

1. **Napełnianie Bałtyku.** Szorstkość dna w cieśninach kalibruje się na relacji przepływ–różnica poziomów. Przepływ wyznacza się ze zmiany objętości Bałtyku (dV/dt z poziomu w Landsort Norra) minus dopływ rzeczny, a różnicę poziomów z mareografów Hornbæk i Gedser. Udział Sundu i Bełtów w przepływie trzeba wziąć z literatury pomiarowej.
2. **Szczyty sztormowe.** Potem opór wiatru, na zbiorze zdarzeń, osobno dla każdego wariantu wymuszenia.

Etapy nie są od siebie niezależne, bo napełnianie zależy też od wiatru i od poziomu na granicy. Dlatego powtarza się je co najmniej raz.

Zbiór zdarzeń to 15–30 sztormów różnych typów, podzielonych na kalibracyjne i walidacyjne:

- wiatr wschodni i duże napełnienie w zachodnim Bałtyku (styczeń 2017, październik 2023),
- sztormy z N–NE przy polskim brzegu (np. październik 2009, grudzień 2013, styczeń 2019),
- Gudrun 2005 dla Zatoki Ryskiej i Fińskiej,
- zdarzenia w Zatoce Botnickiej.

Daty poza 2017, 2019 i 2023 trzeba potwierdzić na danych z mareografów.

Miary jakości:

- scentrowane RMSE anomalii poziomu, osobno dla regionów; cel 5–8 cm w Bałtyku właściwym (reanaliza Copernicus Marine deklaruje 10,8 cm),
- błąd wysokości szczytu bezwzględny i względny (np. poniżej 10%) oraz błąd czasu szczytu,
- zgodność kwantyli 99–99,9%,
- błąd sygnału dolnoprzepustowego w Landsort Norra,
- niżówki sztormowe,
- przesunięcie bezwzględne w BSCD2000, walidowane osobno od dynamiki,
- dla fal: wysokość fali znacznej i okres na bojach.

Okresy lodowe na mareografach Zatoki Botnickiej i Fińskiej są w kalibracji maskowane.

### Jedna kalibracja dla wszystkich warunków

Koga ma jeden zestaw parametrów dla warunków normalnych i ekstremalnych: wspólne tarcie dna i jeden opór wiatru na każdy wariant wymuszenia. Dwie osobno kalibrowane wersje dawałyby różne wyniki dla tego samego zdarzenia i uniemożliwiłyby spójną statystykę z symulacji wieloletniej.

- **Zależność od siły wiatru jest w fizyce.** Współczynnik oporu wiatru rośnie z jego prędkością (formuły Charnocka, Smitha i Bankego). Kalibruje się parametry tej zależności, zamiast budować osobny model na sztormy.
- **Waga ekstremów.** Funkcja celu kalibracji przykłada większą wagę do szczytów sztormowych, bo to główne zastosowanie Kogi.
- **Ocena osobno dla obu warunków.** Miary jakości raportuje się osobno dla okresów normalnych i dla ekstremów (np. powyżej wybranego kwantyla poziomu wody). Dobry wynik w jednych i słaby w drugich to sygnał brakującej fizyki albo błędu wymuszenia, a nie powód do drugiej kalibracji.
- **Podział zdarzeń.** Sztormy dzieli się na kalibracyjne i walidacyjne, żeby nie dopasować modelu do kilku zdarzeń.

Warianty modelu mogą istnieć, ale różnią się konfiguracją, a nie kalibracją: np. szybka konfiguracja do symulacji wieloletniej i gęstsza siatka do pojedynczych zdarzeń. Każdy wariant przechodzi tę samą walidację. Ewentualna korekta statystyczna wyników względem mareografów to osobna warstwa przetwarzania, a nie drugi model.

Raport walidacji powstaje automatycznie dla każdej wersji modelu i trafia do dokumentacji wydania.

## Plan etapów

Prace idą od punktu odniesienia i pilotażu na gotowych danych, przez Kogę, do zagrożenia od strony morza dla całego wybrzeża. Każda faza kończy się kryterium, które trzeba spełnić przed następną.

1. **Faza 0 – fundamenty i punkt odniesienia.** Repozytorium, schemat konfiguracji, kontener z D-Flow FM, pobieranie danych. GTSM-ERA5 w punktach mareografów (miary godzinowe i szczyty) oraz reanaliza Copernicus Marine (średnie dobowe). Równolegle inwentaryzacja układów odniesienia mareografów i sprawdzenie danych do pilotażu. Zadania szczegółowe w sekcji „Przekazanie do wdrożenia”.
   - Kryterium: raport punktu odniesienia dla mareografów Bałtyku, tabela układów odniesienia i jedna komenda, która pobiera dane i buduje uruchamialny model próbny.
2. **Faza 1 – pilotaż zagnieżdżania na GTSM.** Model Zalewu Szczecińskiego i dolnej Odry (SFINCS albo lokalny D-Flow FM 2D) z warunkami z GTSM, jeszcze przed Kogą. Model ma wszystkie trzy ujścia zalewu (Świna, Dziwna, Piana) i lokalne zakotwiczenie poziomu GTSM na mareografie w Świnoujściu. Mareografy w Trzebieży i Szczecinie leżą wewnątrz domeny.
   - Warunek startu: potwierdzona dostępność godzinowych archiwów poziomów w Trzebieży, Szczecinie i Świnoujściu oraz batymetrii niemieckiej części zalewu.
   - Kryterium: pilotaż odtwarza poziomy w Trzebieży i Szczecinie podczas wybranych sztormów.
3. **Faza 2 – Koga 2D, ciągły rok.** Siatka szybka, ERA5, granica w Skagerraku, rozbieg 1–2 miesiące, kurtyna punktów, pomiar czasu obliczeń.
   - Kryterium: poprawne pływy w Kattegacie, sygnał dolnoprzepustowy w Landsort Norra i realistyczny podział przepływu Sund/Bełty.
4. **Faza 3 – kalibracja i symulacja wsteczna.** Kalibracja dwuetapowa z powtórzeniem, warianty ERA5 i CERRA, maska lodu, warstwa średniego poziomu w BSCD2000.
   - Kryterium: Koga nie gorsza od GTSM-ERA5 na mareografach polskiego brzegu, bez błędów systematycznych na pozostałych mareografach Bałtyku, progi z sekcji weryfikacji spełnione.
5. **Faza 4a – Koga w pilotażu i cofka.** Koga zastępuje GTSM w modelu Zalewu Szczecińskiego; cofka na dolnej Odrze.
   - Kryterium: zgodność z mareografami wewnątrz zalewu i na dolnej Odrze.
6. **Faza 4b – fale i spiętrzenie falowe.** Fale (reanaliza falowa albo SWAN), SFINCS z SnapWave na wybranym odcinku otwartego brzegu.
   - Kryterium: zgodność fal z bojami; zasięgi zalewu porównane ze znakami wielkiej wody i zobrazowaniami radarowymi, bo udokumentowanych zasięgów zalewów morskich jest mało.
7. **Faza 4c – XBeach.** Erozja i przerwanie wydm na wybranym odcinku wydmowym, z profilem przed sztormem z pomiarów brzegu albo lidaru.
   - Kryterium: zgodność z pomiarami profilu po historycznym sztormie.
8. **Faza 5 – ekstrema i prawdopodobieństwo łączne.** Poziomy o zadanym prawdopodobieństwie na mareografach i ich przeniesienie wzdłuż brzegu; prawdopodobieństwo łączne poziomu morza i przepływu w ujściach (z oknem opóźnienia); scenariusze wzrostu poziomu morza z ruchami lądu.
   - Kryterium: przedziały ufności podane dla każdego poziomu, konfrontacja z długimi szeregami mareograficznymi.
9. **Faza 6 – całe wybrzeże.** Kolejne odcinki według typu brzegu, ujścia rzek, Zalew Wiślany i Żuławy.

**Etap 3D – dopiero po opanowaniu 2D.** Modele 3D startują dopiero wtedy, gdy Koga przejdzie kryteria fazy 3, a pilotaż z fazy 4a działa na danych z Kogi. Kolejność: test mieszania numerycznego, Sund, Bełty. Wszystko o modelach 3D jest w osobnej karcie: Modele 3D (linia badawcza)

**Odłożone bez terminu:** modele 3D (osobna karta), komenda `extract`, granica na Morzu Północnym (wariant C), zespół EURO-CORDEX, Delft-FEWS, Delft-FIAT.

**Wykonalność.** Szacunek z recenzji: fazy 0–3 w obecnym kształcie to 18–24 miesiące pracy częściowej jednej osoby; do weryfikacji po fazie 0. Najwięcej czasu pochłoną dane (układy mareografów, kontrola jakości), a nie kod.

## Otwarte decyzje

Przed importem dfm\_tools w fazie 0 autor rozstrzyga kwestię licencji, a przed fazą 1 odcinek pilotażowy; pozostałe otwarte decyzje mogą poczekać. Decyzje ze statusem „Podjęta” są wiążące dla wdrożenia.

| Decyzja | Opcje | Wybór albo rekomendacja | Status | Potrzebna przed |
| --- | --- | --- | --- | --- |
| Docelowe zastosowanie | — | zagrożenie od strony morza dla całego polskiego wybrzeża | Podjęta | faza 0 |
| Granica zachodnia | A / B / C | B: zachodni Skagerrak; C odłożony | Podjęta | faza 2 |
| Zalewy Wiślany i Szczeciński | w Kodze / tylko w modelach potomnych | poza Kogą; modele zalewów obowiązkowe, Zalew Szczeciński z trzema ujściami (Świna, Dziwna, Piana) | Podjęta | faza 1 |
| Układ wysokościowy wyników | średni poziom modelu / BSCD2000 | BSCD2000: anomalia plus warstwa średniego poziomu kotwiczona na mareografach (dowiązania z serwisów krajowych i PSMSL); w pilotażu lokalne zakotwiczenie w Świnoujściu | Podjęta | faza 1 |
| Pola modelowe (reanalizy, GTSM, Copernicus Marine) | Koga / Kartograf lub Obserwator | Koga; Kartograf tylko dla danych stałych i wolnozmiennych | Podjęta | faza 0 |
| Warunek brzegowy modeli potomnych | poziom wody / Riemann | poziom wody od strony morza, Neumann na bokach; Riemann tylko jako opcja przy odbiciach; bez wygaszania wiatru | Podjęta | faza 1 |
| Punkty zapisu Kogi | punkty dodawane przed każdym przebiegiem / stała kurtyna | stała kurtyna co komórkę Kogi wzdłuż izobaty 15–20 m na polskim brzegu plus punkty analityczne | Podjęta | faza 2 |
| Odcinek pilotażowy | Zalew Szczeciński i dolna Odra / Zatoka Gdańska i Żuławy | Zalew Szczeciński i dolna Odra, po sprawdzeniu dostępności danych | Otwarta | faza 1 |
| Infrastruktura obliczeń | własny serwer / chmura | własny serwer, chmura do długich serii | Otwarta | faza 2 |
| Wymuszenie | ERA5 / CERRA / oba / z korektą obserwacjami | ERA5 i CERRA jako dwa warianty, bez korekty kwantylowej | Podjęta | faza 3 |
| Okres symulacji wstecznej | zakres CERRA / ERA5 od 1950 r. | CERRA w swoim zakresie, ERA5 1950–dziś do statystyki | Podjęta | faza 3 |
| Kalibracja | jedna / osobne dla warunków normalnych i ekstremalnych | jedna kalibracja dwuetapowa z powtórzeniem: wspólne tarcie, opór wiatru osobny dla każdego wymuszenia | Podjęta | faza 3 |
| Lód | pominąć / maska / redukcja naprężenia | maska w kalibracji i flaga jakości w zimach lodowych; redukcja naprężenia do rozważenia | Podjęta | faza 3 |
| Falowanie | reanaliza falowa Copernicus Marine / własny regionalny SWAN | najpierw reanaliza; SWAN, gdy potrzebne widma | Podjęta | faza 4b |
| Modele 3D | w trakcie 2D / po opanowaniu 2D | osobna karta; po opanowaniu 2D; kolejność: test mieszania, Sund, Bełty | Podjęta | po fazie 4a |
| Domena 3D Bełtów | wariant A / wariant B | do decyzji przed etapem 3D (karta modeli 3D) | Otwarta | etap 3D |
| Licencja a zależności | import dfm\_tools (GPL) w pakiecie MIT / tylko binaria z kontenera | sprawdzić licencję dfm\_tools; wywoływanie binariów z kontenera jest bezpieczne | Otwarta | import dfm\_tools w fazie 0 |

## Ryzyka

Największe ryzyka leżą w danych wejściowych i w cieśninach, a nie w wyborze oprogramowania.

- **Układy odniesienia mareografów.** Bez niwelacyjnie dowiązanych zer nie da się zakotwiczyć średniego poziomu w BSCD2000, a błąd przesunięcia przechodzi 1:1 w głębokość zalewu. Ograniczenie: zacząć porządkowanie w fazie 0, walidować dynamikę i przesunięcie osobno.
- **Zaniżony wiatr.** Reanalizy wygładzają szczyty wiatru, przez co model zaniża spiętrzenia. Ograniczenie: dwa warianty wymuszenia, opór wiatru jako parametr efektywny, jawna niepewność.
- **Ogon rozkładu.** 37–40 lat hindcastu daje poziom 100-letni z niepewnością rzędu kilkudziesięciu centymetrów, a hindcasty na reanalizach zaniżają ekstrema. Ograniczenie: statystyka na mareografach, model jako interpolator, przedziały ufności, długi przebieg ERA5.
- **Cieśniny i progi.** Błędne przekroje progów w Bełtach i Sundzie zaburzają wymianę wody i średni poziom całego Bałtyku. Ograniczenie: najlepsza batymetria w cieśninach i kalibracja na sygnale dolnoprzepustowym.
- **Niespójne wymuszenia na granicy.** GTSM liczono z innym wiatrem niż Kogę i bez sygnału sterycznego. Ograniczenie: kontrola na mareografach Tregde, Hirtshals i Skagen, korekta dolnoprzepustowa.
- **Zakres pracy.** Fazy 0–3 to według szacunku z recenzji 18–24 miesiące pracy częściowej jednej osoby. Ograniczenie: ścisła kolejność faz i odłożenie 3D, wariantu C i zespołu klimatycznego.
- **Zależność od Obserwatora i Kartografa.** Brak danych albo zmiana ich interfejsu blokuje Kogę. Ograniczenie: stabilne interfejsy, przypięte wersje, lokalna kopia danych wejściowych dla każdego przebiegu.
- **Zmiany w bibliotekach Deltares.** Szybko zmieniające się interfejsy mogą zepsuć budowanie modelu. Ograniczenie: przypięte wersje, testy w CI.
- **Licencje.** dfm\_tools jest na licencji GPL, a Koga na MIT. Ograniczenie: decyzja przed pierwszym wydaniem.

## Przekazanie do wdrożenia

Agent wdrażający realizuje fazę 0, a kolejne fazy dopiero po akceptacji autora. Decyzje ze statusem „Podjęta” są wiążące; decyzje „Otwarta” agent zgłasza autorowi zamiast rozstrzygać samodzielnie. Karta „Modele 3D (linia badawcza)” nie wchodzi w zakres wdrożenia.

### Zasady pracy

- **Repozytorium.** Nazwa `koga`, GitHub autora, ekosystem Nogat. Kod, komentarze i docstringi (styl NumPy) po angielsku; README i dokumentacja po polsku. Licencja MIT, `pyproject.toml` zgodny z PEP 639. Bez publikacji na PyPI.
- **Dane poza Gitem.** Siatki, wymuszenia i wyniki trafiają do katalogu danych wskazanego w konfiguracji; w repozytorium są tylko kod, konfiguracje i małe pliki testowe.
- **Klucze dostępu** (Copernicus Climate Data Store, Copernicus Marine) tylko w zmiennych środowiskowych albo w plikach konfiguracyjnych użytkownika poza repozytorium; nigdy w kodzie ani w Gicie.
- **Wersje.** dfm\_tools, HYDROLIB-core, MeshKernel, xugrid i D-Flow FM przypięte; aktualizacje świadome, z testami.
- **Źródła danych.** Obserwacje wyłącznie przez Obserwatora, dane przestrzenne stałe i wolnozmienne przez Kartografa, pola modelowe przez moduł `fields/` Kogi. Brakujące źródło obserwacji lub danych przestrzennych zgłasza się autorowi jako zadanie dla Obserwatora albo Kartografa, a nie implementuje w Kodze.
- **Bez prac spoza zakresu:** modele 3D, komenda `extract`, wariant C granicy, zespół EURO-CORDEX, Delft-FEWS, Delft-FIAT.
- **Licencja zależności.** Przed dodaniem dfm\_tools (GPL) jako zależności pakietu MIT agent czeka na decyzję autora.

### Zadania fazy 0

- [ ] Szkielet repozytorium według sekcji „Struktura repozytorium”, z CI uruchamiającym testy budowania plików modelu bez D-Flow FM.
- [ ] Schemat konfiguracji (YAML z walidacją): domena z położeniem granicy jako parametrem, dwie konfiguracje siatki (szybka i dokładna), okresy, warianty wymuszenia (ERA5, CERRA), układ wysokościowy z epoką, katalog danych, kurtyna i punkty analityczne.
- [ ] Kontener D-Flow FM: ustalić źródło (obraz Deltares albo kompilacja z kodu Deltares/Delft3D na GitHubie), przypiąć wersję, uruchomić przykładowy model.
- [ ] Moduł `fields/`: pobieranie ERA5, CERRA i GTSM-ERA5 z Copernicus Climate Data Store oraz produktów Copernicus Marine.
- [ ] Moduł `sources/`: adapter Obserwatora (mareografy, przepływy, stacje kotwiczone) i Kartografa (batymetria, linia brzegowa, granice zlewni).
- [ ] Raport punktu odniesienia: GTSM-ERA5 w punktach mareografów Bałtyku (miary godzinowe i szczyty sztormowe z sekcji weryfikacji) oraz reanaliza Copernicus Marine (średnie dobowe).
- [ ] Inwentaryzacja układów odniesienia mareografów: tabela stacja, kraj, układ, dowiązanie, źródło (serwisy krajowe, PSMSL), co najmniej dla mareografów polskich i sąsiednich.
- [ ] Sprawdzenia przed fazą 1: zakres lat CERRA w CDS; czy reanaliza Copernicus Marine ma godzinowy zbiór poziomu; godzinowe archiwa poziomów w Trzebieży, Szczecinie i Świnoujściu; batymetria niemieckiej części Zalewu Szczecińskiego; licencja dfm\_tools; zbiór CDS z GTSM-ERA5.

Odbiór fazy 0: raport punktu odniesienia, tabela układów odniesienia mareografów, wyniki sprawdzeń przed fazą 1 i jedna komenda, która pobiera dane i buduje uruchamialny model próbny.

### Dostęp do danych

| Źródło | Identyfikator albo adres | Uwagi |
| --- | --- | --- |
| Obserwator, API | instancja testowa https://obserwator-test.debever.pl/api/: lista stacji `files/stations?format=csv` albo `geojson`; opis stacji ze zbiorami i zakresem dat zmiennych `stations/{kod}`; szereg `series/{zbiór}/{kod}?start=RRRR-MM-DD&end=RRRR-MM-DD` | sprawdzone 9.12.2026 (wersja 3.9.3); adres produkcyjny i stabilność API potwierdzić z autorem |
| Obserwator, zbiory | `xx.cmems.tide_gauge_hourly` (mareografy), `xx.cmems.mooring_hourly` (platformy), `pl.imgw.hydro_daily`, `se.smhi.hydro_daily`, `fi.syke.hydro_daily`, `pl.imgw.meteo_synop_daily`, `se.smhi.meteo_daily`, `fi.fmi.meteo_daily` | kody stacji np. `CMEMS-Gdansk` (poziom od 2005 r.); pole `sea_level_datum` platform jest puste |
| Obserwator, wiersz poleceń | `obserwator stations export --format csv --output obserwator_stations.csv` | eksport listy stacji |
| Kartograf | — | interfejs sprawdzić w repozytorium Kartografa |
| ERA5 | Copernicus Climate Data Store, `reanalysis-era5-single-levels` | biblioteka `cdsapi` |
| CERRA | Copernicus Climate Data Store, `reanalysis-cerra-single-levels` | analizy co 3 h, siatka Lamberta |
| GTSM-ERA5 | Copernicus Climate Data Store; identyfikator zbioru do ustalenia | 1950–2024, co 10 min |
| Reanaliza bałtycka | Copernicus Marine, `BALTICSEA_MULTIYEAR_PHY_003_011` | zbiory dobowe, miesięczne, roczne; statyczne MDT; biblioteka `copernicusmarine` |
| Produkt prognostyczny | Copernicus Marine, `BALTICSEA_ANALYSISFORECAST_PHY_003_006` | poziom wody z gęstym krokiem czasowym, ostatnie lata |
| Batymetria, linia brzegowa | EMODnet, OpenStreetMap przez Kartografa | ujednolicić układy odniesienia głębokości |

### Pytania do autora przed startem

- Odcinek pilotażowy: czy zatwierdza Zalew Szczeciński i dolną Odrę?
- Wersja Pythona i właściciel repozytorium na GitHubie.
- Adres produkcyjny API Obserwatora i jego gwarancje zgodności.
- Interfejs Kartografa do batymetrii i linii brzegowej.
- Import dfm\_tools (GPL) w pakiecie MIT.

Źródła użyte w tej sekcji: [reanaliza bałtycka Copernicus Marine](https://data.marine.copernicus.eu/product/BALTICSEA_MULTIYEAR_PHY_003_011/description), [GTSM-ERA5, ESSD 2026](https://essd.copernicus.org/articles/18/5759/2026/), [CERRA w CDS](https://cds.climate.copernicus.eu/datasets/reanalysis-cerra-single-levels), [Obserwator, instancja testowa](https://obserwator-test.debever.pl/).

Recenzja merytoryczna dokumentu i karta „Modele 3D (linia badawcza)” są osobnymi kartami dokumentu źródłowego.
