# Radio RMF ON i ZET – Home Assistant

![status](https://img.shields.io/badge/status-stable-brightgreen) ![Marketplace](https://img.shields.io/badge/Marketplace-custom-41BDF5) ![version](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2Fjaque66%2Fha-radio-pl%2Fmain%2Fcustom_components%2Fradio_pl%2Fmanifest.json&query=%24.version&label=version&color=0078b8)

**PL** – Ponad 300 stacji radiowych w Home Assistancie: **RMF ON** (lista pobierana z rmfon.pl), **Grupa ZET**, **Eska i VOX**, **Złote Przeboje i TOK FM**, **Polskie Radio** (ogólnopolskie i regionalne), stacje internetowe, taneczne, lokalne, studenckie i zagraniczne. Zawiera **własną kartę** `custom:radio-pl-card` – nie trzeba jej instalować osobno ani dodawać zasobu: integracja ładuje ją sama.

**EN** – Over 300 radio stations in Home Assistant: **RMF ON** (station list from rmfon.pl), **ZET group**, **Eska and VOX**, **Złote Przeboje and TOK FM**, **Polish Radio** (national and regional), plus internet, dance, local, student and international stations. It ships its **own card** `custom:radio-pl-card` – no separate install or resource is needed: the integration loads it automatically.

## Funkcje
- Stacje w grupach nadawców, a w każdej grupie kategorie – wybierane z list rozwijanych. Do tego wyszukiwarka i ulubione.
- Odtwarzacz z okładką, wykonawcą i tytułem, głośnością oraz przyciskami poprzedniej i następnej stacji z wybranej listy.
- Radio na jednym lub kilku urządzeniach naraz (Cast, ESPHome, Sonos, DLNA… dowolny `media_player` obsługujący odtwarzanie mediów), także w przeglądarce, w której otwarto kartę (Browser Mod).
- **Minutnik wyłączenia** (`radio_pl.sleep`).
- Na tablecie i komputerze stacje po lewej, odtwarzacz po prawej; na telefonie odtwarzacz nad listą.
- „Teraz gra” w czujniku `sensor.radio_pl_now_playing` – także dla odtwarzaczy, które same nie pokazują tytułu. Nie każda stacja podaje tytuły utworów.
- Źródło mediów z tym samym podziałem na grupy oraz usługi `radio_pl.play`, `radio_pl.stop`, `radio_pl.refresh`, `radio_pl.sleep`.
- Opcjonalnie: radio na odbiorniku TV z Androidem przez stronę `/radio_pl/tv` (DashCast) – patrz niżej.

## Features
- Stations arranged by broadcaster group with categories inside each group, picked from dropdown lists. Search and favourites included.
- Player with cover, artist and title, volume, and previous / next station buttons that follow the selected list.
- Play on one or several devices at once (Cast, ESPHome, Sonos, DLNA… any `media_player` that can play media), including the browser that shows the card (Browser Mod).
- **Sleep timer** (`radio_pl.sleep`).
- On tablets and desktops stations are on the left and the player on the right; on phones the player is above the list.
- Now playing in `sensor.radio_pl_now_playing`, also for players that show no title themselves. Not every station provides track titles.
- Media source with the same groups, and the actions `radio_pl.play`, `radio_pl.stop`, `radio_pl.refresh`, `radio_pl.sleep`.
- Optional: radio on an Android TV box through the `/radio_pl/tv` page (DashCast) – see below.

## Instalacja / Installation
**PL:** Marketplace → *Dodaj z linku* → `https://github.com/jaque66/ha-radio-pl`, typ *Integracja* → zainstaluj → restart HA → *Ustawienia → Urządzenia i usługi → Dodaj integrację → „Radio RMF ON i ZET”*.

**EN:** Marketplace → add from link → `https://github.com/jaque66/ha-radio-pl`, type *Integration* → install → restart HA → *Settings → Devices & services → Add integration → “Radio RMF ON i ZET”*.

Ręcznie / manually: skopiuj / copy `custom_components/radio_pl` → `/config/custom_components/`.

## Karta / Card
```yaml
type: custom:radio-pl-card
title: Radio
players:            # opcjonalnie: tylko te odtwarzacze / optional: limit the players
  - media_player.salon
```
Karta jest też używana jako widok „Radio” w dashboardzie [Aurora One](https://github.com/jaque66/aurora-one). / The card is also used as the Radio view in the [Aurora One](https://github.com/jaque66/aurora-one) dashboard.

## Usługi / Services
```yaml
action: radio_pl.play
data:
  station: "RMF FM"
  entity_id: media_player.salon
  volume_level: 0.3
```
`radio_pl.stop`, `radio_pl.sleep` (`minutes`, `entity_id`), `radio_pl.refresh` (odśwież listę stacji).

## Radio na TV / dekoderze z Androidem (zaawansowane)
Zwykły Cast z Lovelace bywa zawodny na dekoderach. Integracja potrafi otworzyć stronę radia (`/radio_pl/tv`) w przeglądarce odbiornika. Wymaga mapowania w `custom_components/radio_pl/const.py` (`TV_BROWSER`, opcjonalnie `TV_WEATHER`, `TV_PAGE_BASE`) – domyślnie puste, więc funkcja jest wyłączona.

## Uwagi / Notes
- Strumienie i listy stacji należą do ich nadawców; integracja tylko je odtwarza i nie jest powiązana z żadnym z nich. / Streams and station lists belong to their broadcasters; this project is not affiliated with any of them.
- Karta ma w adresie skrót zawartości pliku, więc po aktualizacji integracji zrestartuj HA, by przeglądarki pobrały nową wersję. / After updating, restart HA so browsers fetch the new card.

## Licencja / License
MIT
