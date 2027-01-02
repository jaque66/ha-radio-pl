# Changelog / Historia zmian

## 1.4.0 – w przygotowaniu / in progress

**Restart Home Assistanta:** potrzebny po aktualizacji. / **Home Assistant restart:** required after the update.

**PL**
- Karta: **głośność dekoderów i telewizorów z Android TV** – gdy wybrane urządzenie nie pozwala ustawić poziomu przez Cast, karta pokazuje przyciski ciszej, głośniej i wycisz. Działają przez integrację Android TV Remote (encja o tej samej nazwie co odtwarzacz); przytrzymanie zmienia głośność dalej.
- Karta: **na każdym urządzeniu inna stacja** – przy kilku urządzeniach nad kartą „teraz gra” jest rząd przycisków z ich nazwami i stacjami. Stacja, głośność, pauza, następna / poprzednia, stop i minutnik dotyczą wybranego urządzenia; „Razem” steruje wszystkimi wybranymi naraz.
- Strona radia na TV: nowy wygląd i **ustawienia w edytorze Aurora One** (2.9 lub nowsza: Edytuj → Radio na TV): osiem układów (m.in. płyta winylowa, okładka w tle, korektor i radio retro), wybór elementów, tło, kolor i wielkość napisów.

**EN**
- Card: **volume for Android TV boxes and TVs** – when the selected device does not allow setting the level over Cast, the card shows volume down, volume up and mute buttons. They use the Android TV Remote integration (an entity with the same name as the player); hold to keep changing the volume.
- Card: **a different station on each device** – with several devices, a row of buttons above “now playing” shows their names and stations. Station, volume, pause, next / previous, stop and the sleep timer apply to the chosen device; “Together” controls all selected devices at once.
- Radio page on TV: a new look and **settings in the Aurora One editor** (2.9 or newer: Edit → Radio on TV): eight layouts (including vinyl record, cover background, equalizer and retro radio), a choice of elements, background, colour and text size.

## 1.3.1 – 2026-12-31

**Restart Home Assistanta:** potrzebny po aktualizacji. / **Home Assistant restart:** required after the update.

**PL**
- Nowa nazwa: **Radio Aurora** (wcześniej „Radio RMF ON i ZET”) – w Marketplace, na liście integracji, w przeglądarce mediów i na liście kart. Nic nie trzeba przestawiać: domena `radio_pl`, karta `custom:radio-pl-card`, usługi, czujnik i ulubione działają jak dotąd.
- Karta po angielsku: język bierze z ustawień użytkownika Home Assistanta (albo z opcji karty `language: pl` / `en`); przetłumaczone są też nazwy grup i kategorii stacji.
- Integracja dodana wcześniej zachowuje swój dotychczasowy tytuł na liście; można go zmienić w menu ⋮ → Zmień nazwę.

**EN**
- New name: **Radio Aurora** (previously “Radio RMF ON i ZET”) – in the Marketplace, the integration list, the media browser and the card list. Nothing to change on your side: the `radio_pl` domain, the `custom:radio-pl-card` card, actions, sensor and favourites work as before.
- The card is now available in English: it follows the Home Assistant user language (or the card option `language: pl` / `en`); station group and category names are translated too.
- An integration added earlier keeps its current title in the list; you can change it under ⋮ → Rename.

## 1.3.0 – 2026-12-31

**Restart Home Assistanta:** potrzebny po aktualizacji. / **Home Assistant restart:** required after the update.

**PL**
- Karta: atrybut `fill` dla dashboardów o stałej wysokości – przewija się tylko lista stacji, a odtwarzacz dopasowuje się i jest widoczny w całości.
- Karta: lista urządzeń otwierana w górę nie wychodzi już poza kartę.

**EN**
- Card: `fill` attribute for fixed-height dashboards – only the station list scrolls, and the player adapts and stays fully visible.
- Card: the device list no longer extends beyond the card when it opens upwards.

## 1.2.0 – 2026-12-30

**Restart Home Assistanta:** potrzebny po aktualizacji. / **Home Assistant restart:** required after the update.

**PL**
- Karta: na szerokim ekranie (tablet, komputer) stacje są po lewej, a odtwarzacz z dużą okładką po prawej. Na telefonie odtwarzacz jest nad stacjami.
- Karta: stacje jako lista (logo, nazwa, grupy) zamiast kafelków.
- Stacje uporządkowane w grupach nadawców (RMF, Grupa ZET, Eska i VOX, Złote Przeboje i TOK FM, Polskie Radio, Internetowe, Disco i dance, Lokalne, Świat), a w każdej grupie kategorie. Ten sam podział jest w przeglądarce mediów.
- Ponad 100 nowych stacji, m.in. Polskie Radio (ogólnopolskie i regionalne), TOK FM, Radio Pogoda, Radio Nowy Świat, Eska w miastach, stacje lokalne, studenckie i zagraniczne.
- Karta: grupa i kategoria wybierane z list rozwijanych, z liczbą stacji przy każdej pozycji.
- Odtwarzacz: przyciski poprzedniej i następnej stacji z aktualnie wybranej listy.
- Wybór urządzeń jest na dole odtwarzacza jako lista rozwijana (można zaznaczyć kilka).
- Poprawka: zmiana stanu odtwarzacza nie powoduje już błędu „thread safety” w logach.

**EN**
- Card: on wide screens (tablet, desktop) stations are on the left and the player with a large cover is on the right. On phones the player stays above the stations.
- Card: stations shown as a list (logo, name, groups) instead of tiles.
- Stations are organised by broadcaster group (RMF, ZET, Eska and VOX, Złote Przeboje and TOK FM, Polish Radio, Internet, Disco and dance, Local, World) with categories inside each group. The media browser uses the same layout.
- Over 100 new stations, including Polish Radio (national and regional), TOK FM, Radio Pogoda, Radio Nowy Świat, Eska city stations, and local, student and international stations.
- Card: group and category are picked from dropdown lists that show the number of stations for each entry.
- Player: previous and next station buttons that follow the currently selected list.
- Device choice moved to the bottom of the player as a dropdown list (several devices can be selected).
- Fix: player state changes no longer cause a thread-safety error in the log.

## 1.1.2 – 2026-12-04

**PL**
- Karta: nowa pozycja „To urządzenie (ta przeglądarka)” na górze listy odtwarzaczy – odtwarzacz Browser Mod przeglądarki, w której otwarto kartę. Działa tak samo przy połączeniu lokalnym i z zewnątrz (Browser Mod tworzy dla nich osobne urządzenia).

**EN**
- Card: new “This device (this browser)” entry at the top of the player list – the Browser Mod player of the browser that shows the card. Works the same for local and remote connections (Browser Mod creates separate devices for them).

## 1.1.1 – 2026-12-04

**PL**
- Karta: licznik wybranych urządzeń i odtwarzanie biorą pod uwagę tylko odtwarzacze widoczne na liście karty. Zapamiętany wybór mógł zawierać odtwarzacz spoza listy – licznik pokazywał wtedy np. 2 urządzenia przy jednym widocznym, a stacja grała też na ukrytym.

**EN**
- Card: the selected-device counter and playback only use players shown in the card list. A remembered selection could contain a player outside the list – the counter then showed e.g. 2 devices with one visible, and the station also played on the hidden one.

## 1.1.0 – 2026-11-27

**PL**
- Pierwsze publiczne wydanie: stacje RMF ON i Eurozet (Radio ZET, Chilli ZET i kanały tematyczne), wbudowana karta `radio-pl-card` (wyszukiwarka, ulubione, wybór odtwarzaczy, głośność, minutnik usypiania), czujnik „Teraz gra”, źródło mediów, usługi `radio_pl.play` / `stop` / `refresh` / `sleep`, opcjonalnie radio na TV z Androidem przez DashCast.

**EN**
- First public release: RMF ON and Eurozet stations (Radio ZET, Chilli ZET and themed channels), built-in `radio-pl-card` (search, favourites, player selection, volume, sleep timer), “Now playing” sensor, media source, services `radio_pl.play` / `stop` / `refresh` / `sleep`, optional radio on Android TV via DashCast.
