# Radio RMF ON i ZET – Home Assistant

![status](https://img.shields.io/badge/status-stable-brightgreen) ![HACS](https://img.shields.io/badge/HACS-custom-41BDF5) ![version](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2Fjaque66%2Fha-radio-pl%2Fmain%2Fcustom_components%2Fradio_pl%2Fmanifest.json&query=%24.version&label=version&color=0078b8)

**PL** – Integracja Home Assistanta z internetowymi stacjami **RMF ON** (lista pobierana z rmfon.pl) i **Eurozet** (Radio ZET, Chilli ZET i kanały tematyczne). Zawiera **własną kartę Lovelace** `custom:radio-pl-card` – nie trzeba jej instalować osobno ani dodawać zasobu: integracja ładuje ją sama.

**EN** – Home Assistant integration for the **RMF ON** (station list from rmfon.pl) and **Eurozet** internet radio stations (Radio ZET, Chilli ZET and themed channels). It ships its **own Lovelace card** `custom:radio-pl-card` – no separate install or Lovelace resource is needed: the integration loads it automatically.

## Funkcje / Features
- Lista stacji z wyszukiwarką i ostatnio granymi, wybór odtwarzacza (Cast, ESPHome, Sonos, DLNA… dowolny `media_player` z obsługą odtwarzania mediów), głośność, **minutnik usypiania** (`radio_pl.sleep`).
- „Teraz gra” (artysta i tytuł) w czujniku `sensor.radio_pl_now_playing` – także dla odtwarzaczy, które same nie pokazują metadanych.
- Źródło mediów (Media Browser), usługi `radio_pl.play`, `radio_pl.stop`, `radio_pl.refresh`, `radio_pl.sleep`.
- Opcjonalnie: radio na odbiorniku TV z Androidem przez stronę `/radio_pl/tv` (DashCast) – patrz niżej.

## Instalacja / Installation
**HACS** → ⋮ → *Custom repositories* → `https://github.com/jaque66/ha-radio-pl` (kategoria *Integration*) → zainstaluj → restart HA → *Ustawienia → Urządzenia i usługi → Dodaj integrację → „Radio RMF ON i ZET”*.
Ręcznie / manually: skopiuj `custom_components/radio_pl` do `/config/custom_components/`.

## Karta / Card
```yaml
type: custom:radio-pl-card
title: Radio
players:            # opcjonalnie: tylko te odtwarzacze / optional: limit the players
  - media_player.salon
```
Karta jest też używana jako widok „Radio” w dashboardzie **Aurora Pulse** (patrz [dashboard-aurora-manager](https://github.com/jaque66/dashboard-aurora-manager)).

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
- Strumienie i listy stacji należą do ich nadawców; integracja tylko je odtwarza i nie jest powiązana z RMF ani Eurozet. / Streams and station lists belong to their broadcasters; this project is not affiliated with RMF or Eurozet.
- Karta ma w adresie skrót zawartości pliku, więc po aktualizacji integracji zrestartuj HA, by przeglądarki pobrały nową wersję. / After updating, restart HA so browsers fetch the new card.

## Licencja / License
MIT
