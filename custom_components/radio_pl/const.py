"""Stałe integracji Radio RMF ON i ZET."""

DOMAIN = "radio_pl"

CONF_TARGETS = "targets"
CONF_FORMAT = "format"
CONF_CONTENT_TYPE = "content_type"

FORMAT_MP3 = "mp3"
FORMAT_AAC = "aac"
DEFAULT_FORMAT = FORMAT_MP3
DEFAULT_CONTENT_TYPE = "music"

RMFON_APP_URL = "https://www.rmfon.pl/json/app.txt"
RMFON_PLAYLIST_URL = "https://www.rmfon.pl/stacje/playlista_{id}.json.txt"
RMFON_STATION_PAGE = "https://www.rmfon.pl/{slug}"

REFRESH_INTERVAL_HOURS = 12
NOW_PLAYING_TTL = 20  # s
USER_AGENT = "Mozilla/5.0 (HomeAssistant radio_pl)"

CARD_URL = "/radio_pl/radio-pl-card.js"
CARD_VERSION = "1.0.4"

STORAGE_KEY = f"{DOMAIN}.stations"
STORAGE_VERSION = 1

SIGNAL_ACTIVE = f"{DOMAIN}_active"
SENSOR_ENTITY_ID = "sensor.radio_pl_now_playing"
GRACE_SECONDS = 25


# Odbiorniki TV z Androidem (opcjonalnie): radio otwiera strone /radio_pl/tv w przegladarce odbiornika (DashCast), bo zwykly Cast
# z Lovelace bywa zawodny. klucz = encja Cast albo Android TV Remote, wartosc = (encja Android TV Remote, pilot do powrotu na ekran
# glowny, encja Cast do zatrzymania sesji). Domyslnie puste - uzupelnij, jesli chcesz grac radio na dekoderze/TV:
# TV_BROWSER = {"media_player.moj_tv": ("media_player.moj_tv_remote", "remote.moj_tv", "media_player.moj_tv")}
TV_BROWSER: dict = {}

# pogoda w lewym rogu strony TV: (temperatura, wilgotnosc, encja pogody) - puste = bez pogody
TV_WEATHER = ("", "", "")

# adres strony radia wyswietlanej na TV (DashCast); puste = adres wewnetrzny Home Assistanta
TV_PAGE_BASE = ""
