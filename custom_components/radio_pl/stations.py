"""Lista stacji: RMF ON (pobierana z serwisu) i Eurozet (Radio ZET i kanały tematyczne)."""

from __future__ import annotations

from typing import Any

# kod strumienia -> (nazwa, grupa, host)
_ZT = "https://zt.cdn.eurozet.pl/{}.mp3"
_CH = "https://ch.cdn.eurozet.pl/{}.mp3"
_AN = "https://an.cdn.eurozet.pl/{}.mp3"
_ML = "https://ml.cdn.eurozet.pl/{}.mp3"

# (id, nazwa, grupa, adres strumienia, kolor logo)
EUROZET: list[tuple[str, str, str, str, str]] = [
    ("zet", "Radio ZET", "Radio ZET", _ZT.format("zet-net"), "#e4002b"),
    ("zet_hity", "ZET Same Hity", "Radio ZET", _ZT.format("ZETHIT"), "#e4002b"),
    ("zet_pl", "ZET Po Polsku", "Radio ZET", _ZT.format("ZETPL1"), "#e4002b"),
    ("zet_poprock", "ZET Pop Rock", "Radio ZET", _ZT.format("ZETPRK"), "#e4002b"),
    ("zet_impreza", "ZET Impreza", "Radio ZET", _ZT.format("ZETPAR"), "#e4002b"),
    ("zet_dance", "ZET Dance", "Radio ZET", _ZT.format("ZETDAN"), "#e4002b"),
    ("zet_90", "ZET 90s", "Radio ZET", _ZT.format("ZET090"), "#e4002b"),
    ("zet_2000", "ZET 2000", "Radio ZET", _ZT.format("ZET200"), "#e4002b"),
    ("zet_latino", "ZET Latino", "Radio ZET", _ZT.format("ZETLTN"), "#e4002b"),
    ("zet_love", "ZET Love", "Radio ZET", _ZT.format("ZETLOV"), "#e4002b"),
    ("zet_rower", "ZET na rower", "Radio ZET", _ZT.format("ZETNAR"), "#e4002b"),
    ("zet_swieta", "ZET na Święta", "Radio ZET", _ZT.format("ZETSWI"), "#e4002b"),
    ("chilli", "Chilli ZET", "Chilli ZET", _CH.format("chi-net"), "#ff6a13"),
    ("chilli_biega", "Chilli ZET Biega", "Chilli ZET", _CH.format("CHIRUN"), "#ff6a13"),
    ("chilli_covers", "Chilli ZET Covers", "Chilli ZET", _CH.format("CHICOV"), "#ff6a13"),
    ("chilli_deep", "Chilli ZET Deep", "Chilli ZET", _CH.format("CHIDEP"), "#ff6a13"),
    ("chilli_ladies", "Chilli ZET Ladies", "Chilli ZET", _CH.format("CHILAD"), "#ff6a13"),
    ("chilli_polski", "Chilli ZET Salon polski", "Chilli ZET", _CH.format("CHIPOL"), "#ff6a13"),
    ("chilli_soul", "Chilli ZET Soul", "Chilli ZET", _CH.format("CHISOU"), "#ff6a13"),
    ("meloradio", "Meloradio", "Meloradio", _ZT.format("mel-net"), "#7b3fe4"),
    ("meloradio_fast", "Meloradio Fast Songs", "Meloradio", _ML.format("MELFST"), "#7b3fe4"),
    ("meloradio_dance", "Meloradio Hot Dance", "Meloradio", _ML.format("MELHDN"), "#7b3fe4"),
    ("antyradio", "Antyradio", "Antyradio", _AN.format("ant-web"), "#1c1c1c"),
    ("anty_classic", "Antyradio Classic Rock", "Antyradio", _AN.format("ANTCLA"), "#1c1c1c"),
    ("anty_covers", "Antyradio Covers", "Antyradio", _AN.format("ANTCOV"), "#1c1c1c"),
    ("anty_greatest", "Antyradio Greatest", "Antyradio", _AN.format("ANTGRE"), "#1c1c1c"),
    ("anty_hard", "Antyradio Hard", "Antyradio", _AN.format("ANTHAR"), "#1c1c1c"),
    ("anty_makak", "Antyradio Makak", "Antyradio", _AN.format("ANTMAK"), "#1c1c1c"),
    ("anty_polska", "Antyradio Made In Poland", "Antyradio", _AN.format("ANTPOL"), "#1c1c1c"),
    ("anty_unplugged", "Antyradio Unplugged", "Antyradio", _AN.format("ANTUNP"), "#1c1c1c"),
]


# Eska Group (Radio Eska, VOX FM) i Mega Radio: (id, nazwa, grupa, dostawca, adres strumienia, kolor logo)
OTHER: list[tuple[str, str, str, str, str, str]] = [
    ("eska", "Radio Eska", "Radio Eska", "Eska", "https://ic1.smcdn.pl/2380-1.mp3", "#e6007e"),
    ("eska_gor20", "Eska Gorąca 20", "Radio Eska", "Eska", "https://ic2.smcdn.pl/6130-1.mp3", "#e6007e"),
    ("eska_gor100", "Eska Gorąca 100", "Radio Eska", "Eska", "https://ic1.smcdn.pl/6120-1.mp3", "#e6007e"),
    ("eska_praca", "Eska Do Pracy", "Radio Eska", "Eska", "https://ic2.smcdn.pl/6140-1.mp3", "#e6007e"),
    ("eska_rock", "Eska Rock", "Radio Eska", "Eska", "https://ic2.smcdn.pl/5380-1.mp3", "#1c1c1c"),
    ("vox", "VOX FM", "VOX FM", "Eska", "https://ic2.smcdn.pl/3990-1.mp3", "#ff7a00"),
    ("vox_party", "VOX FM Disco Party", "VOX FM", "Eska", "https://ic1.smcdn.pl/6180-1.mp3", "#ff7a00"),
    ("vox_best", "VOX FM Best Lista", "VOX FM", "Eska", "https://ic1.smcdn.pl/6100-1.mp3", "#ff7a00"),
    ("vox_disco90", "VOX FM Disco 90", "VOX FM", "Eska", "https://ic1.smcdn.pl/6170-1.mp3", "#ff7a00"),
    ("vox_hit22", "VOX FM Hit 22", "VOX FM", "Eska", "https://ic1.smcdn.pl/6020-1.mp3", "#ff7a00"),
    ("mega", "Mega Radio", "Mega Radio", "Mega Radio", "https://stream.rcs.revma.com/q18ty3qhwzzuv", "#0b6bcb"),
    ("r357", "Radio 357", "Radio 357", "Radio 357", "https://stream.radio357.pl/", "#111111"),
    ("zlote", "Radio Złote Przeboje", "Złote Przeboje", "Złote Przeboje", "https://radiostream.pl/tuba9-1.mp3", "#d4a017"),
]


# Pozostale stacje: (id, nazwa, siec, kategoria, adres strumienia, kolor logo). Adresy sprawdzone 2026-12-30.
MORE: list[tuple[str, str, str, str, str, str]] = [
    ("eska2", "Eska 2", "Eska i VOX", "Eska", "https://ic1.smcdn.pl/1530-1.mp3", "#e6007e"),
    ("eska2_kultowe", "Eska 2 Kultowe Polskie", "Eska i VOX", "Eska", "https://waw.ic.smcdn.pl/6040-1.mp3", "#e6007e"),
    ("eska_impreska", "Eska Impreska", "Eska i VOX", "Eska", "https://ic1.smcdn.pl/6030-1.mp3", "#e6007e"),
    ("eska_rock_pl", "Eska Rock Teraz Polski Rock", "Eska i VOX", "Eska Rock", "https://ic2.smcdn.pl/6090-1.mp3", "#1c1c1c"),
    ("eska_krk", "Eska Kraków", "Eska i VOX", "Eska w miastach", "https://ic1.smcdn.pl/2070-1.mp3", "#e6007e"),
    ("eska_wro", "Eska Wrocław", "Eska i VOX", "Eska w miastach", "https://ic2.smcdn.pl/2180-1.mp3", "#e6007e"),
    ("eska_poz", "Eska Poznań", "Eska i VOX", "Eska w miastach", "https://ic2.smcdn.pl/2140-1.mp3", "#e6007e"),
    ("eska_kat", "Eska Śląsk", "Eska i VOX", "Eska w miastach", "https://ic2.smcdn.pl/2220-1.mp3", "#e6007e"),
    ("eska_szc", "Eska Szczecin", "Eska i VOX", "Eska w miastach", "https://ic1.smcdn.pl/2260-1.mp3", "#e6007e"),
    ("eska_rze", "Eska Rzeszów", "Eska i VOX", "Eska w miastach", "https://ic1.smcdn.pl/2240-1.mp3", "#e6007e"),
    ("eska_bia", "Eska Białystok", "Eska i VOX", "Eska w miastach", "https://waw.ic.smcdn.pl/2020-1.mp3", "#e6007e"),
    ("eska_opo", "Eska Opole", "Eska i VOX", "Eska w miastach", "https://waw.ic.smcdn.pl/2120-1.mp3", "#e6007e"),
    ("vibefm", "Vibe FM", "Eska i VOX", "Inne", "https://ic2.smcdn.pl/6490-1.mp3", "#5b2be0"),
    ("melo_slask", "Meloradio Śląsk", "Grupa ZET", "Meloradio", "https://ml.cdn.eurozet.pl/mel-ktw.mp3", "#7b3fe4"),
    ("melo_wro", "Meloradio Wrocław", "Grupa ZET", "Meloradio", "https://ml.cdn.eurozet.pl/mel-wro.mp3", "#7b3fe4"),
    ("melo_poz", "Meloradio Poznań", "Grupa ZET", "Meloradio", "https://ml.cdn.eurozet.pl/mel-poz.mp3", "#7b3fe4"),
    ("anty_slask", "Antyradio Śląsk", "Grupa ZET", "Antyradio", "https://ml.cdn.eurozet.pl/ant-kat.mp3", "#1c1c1c"),
    ("plus", "Radio Plus Warszawa", "Grupa ZET", "Radio Plus i Planeta", "https://pl.cdn.eurozet.pl/plu-waw.mp3", "#0a7d4f"),
    ("plus_gdn", "Radio Plus Gdańsk", "Grupa ZET", "Radio Plus i Planeta", "https://pl.cdn.eurozet.pl/plu-gdn.mp3", "#0a7d4f"),
    ("plus_bdg", "Radio Plus Bydgoszcz", "Grupa ZET", "Radio Plus i Planeta", "https://pl.cdn.eurozet.pl/plu-bdg.mp3", "#0a7d4f"),
    ("planeta", "Planeta FM", "Grupa ZET", "Radio Plus i Planeta", "https://pl.cdn.eurozet.pl/pla-net.mp3", "#1b2a7a"),
    ("zlote_czw", "Złote Przeboje Częstochowa", "Złote Przeboje i TOK FM", "Złote Przeboje", "https://radiostream.pl/tuba8904-1.mp3", "#d4a017"),
    ("zlote_rze", "Złote Przeboje Rzeszów", "Złote Przeboje i TOK FM", "Złote Przeboje", "https://radiostream.pl/tuba8928-1.mp3", "#d4a017"),
    ("zlote_poz", "Złote Przeboje Poznań", "Złote Przeboje i TOK FM", "Złote Przeboje", "https://radiostream.pl/tuba8926-1.mp3", "#d4a017"),
    ("zlote_wro", "Złote Przeboje Wrocław", "Złote Przeboje i TOK FM", "Złote Przeboje", "https://radiostream.pl/tuba8940-1.mp3", "#d4a017"),
    ("zlote_bia", "Złote Przeboje Białystok", "Złote Przeboje i TOK FM", "Złote Przeboje", "https://radiostream.pl/tuba8900-1.mp3", "#d4a017"),
    ("zlote_bdg", "Złote Przeboje Bydgoszcz", "Złote Przeboje i TOK FM", "Złote Przeboje", "https://radiostream.pl/tuba8902-1.mp3", "#d4a017"),
    ("pogoda_waw", "Radio Pogoda Warszawa", "Złote Przeboje i TOK FM", "Radio Pogoda", "https://radiostream.pl/tuba38-1.mp3", "#2b87c8"),
    ("pogoda_poz", "Radio Pogoda Poznań", "Złote Przeboje i TOK FM", "Radio Pogoda", "https://radiostream.pl/tuba138-1.mp3", "#2b87c8"),
    ("pogoda_wro", "Radio Pogoda Wrocław", "Złote Przeboje i TOK FM", "Radio Pogoda", "https://radiostream.pl/tuba142-1.mp3", "#2b87c8"),
    ("pogoda_gdn", "Radio Pogoda Gdańsk", "Złote Przeboje i TOK FM", "Radio Pogoda", "https://radiostream.pl/tuba145-1.mp3", "#2b87c8"),
    ("tokfm", "TOK FM", "Złote Przeboje i TOK FM", "TOK FM i KISS FM", "https://radiostream.pl/tuba10-1.mp3", "#e2001a"),
    ("kissfm", "KISS FM", "Złote Przeboje i TOK FM", "TOK FM i KISS FM", "https://radiostream.pl/tuba8-1.mp3", "#222222"),
    ("pr1", "Jedynka", "Polskie Radio", "Ogólnopolskie", "http://mp3.polskieradio.pl:8900/;.mp3", "#d2232a"),
    ("pr2", "Dwójka", "Polskie Radio", "Ogólnopolskie", "http://mp3.polskieradio.pl:8902/;.mp3", "#7a4a9e"),
    ("pr3", "Trójka", "Polskie Radio", "Ogólnopolskie", "http://mp3.polskieradio.pl:8904/;.mp3", "#f07d00"),
    ("pr4", "Czwórka", "Polskie Radio", "Ogólnopolskie", "http://mp3.polskieradio.pl:8906/;.mp3", "#00a0a0"),
    ("pr24", "Polskie Radio 24", "Polskie Radio", "Ogólnopolskie", "http://stream3.polskieradio.pl:8080/;.mp3", "#b5121b"),
    ("prchopin", "Radio Chopin", "Polskie Radio", "Tematyczne", "http://mp3.polskieradio.pl:8910/;.mp3", "#5a3b28"),
    ("prkier", "Polskie Radio Kierowców", "Polskie Radio", "Tematyczne", "http://stream3.polskieradio.pl:8918/;.mp3", "#1f5fa8"),
    ("katowice", "Radio Katowice", "Polskie Radio", "Regionalne", "http://stream4.nadaje.com:9212/radiokatowice", "#0c4da2"),
    ("krakow", "Radio Kraków", "Polskie Radio", "Regionalne", "http://stream3.nadaje.com:9116/radiokrakow", "#0c4da2"),
    ("wroclaw", "Radio Wrocław", "Polskie Radio", "Regionalne", "http://stream4.nadaje.com:9240/prw", "#0c4da2"),
    ("ram", "Radio RAM", "Polskie Radio", "Regionalne", "https://stream2.prw.pl:8001/radioram", "#c4007a"),
    ("rzeszow", "Radio Rzeszów", "Polskie Radio", "Regionalne", "https://streaming.g-news.pl:8040/rzeszow", "#0c4da2"),
    ("szczecin", "Radio Szczecin", "Polskie Radio", "Regionalne", "http://stream4.nadaje.com:11986/prs", "#0c4da2"),
    ("lublin", "Radio Lublin", "Polskie Radio", "Regionalne", "https://streaming.radio.lublin.pl:8843/128k", "#0c4da2"),
    ("freee", "Radio Freee", "Polskie Radio", "Regionalne", "https://streaming.radio.lublin.pl:8843/radiofreee", "#19a34a"),
    ("lodz", "Radio Łódź", "Polskie Radio", "Regionalne", "https://stream.radiolodz.pl/RadioLodz-1-HQ.aac", "#0c4da2"),
    ("opole", "Radio Opole", "Polskie Radio", "Regionalne", "https://audio.radio.opole.pl/ro1aac", "#0c4da2"),
    ("poznan", "Radio Poznań", "Polskie Radio", "Regionalne", "http://stream4.nadaje.com:8578/poznan", "#0c4da2"),
    ("rdc", "Radio dla Ciebie (RDC)", "Polskie Radio", "Regionalne", "http://stream2.nadaje.com:11140/rdc", "#0c4da2"),
    ("nowyswiat", "Radio Nowy Świat", "Internetowe", "Ogólnopolskie", "https://stream.nowyswiat.online/mp3", "#e4572e"),
    ("rockserwis", "Rockserwis FM", "Internetowe", "Ogólnopolskie", "http://radio.rockserwis.fm/live", "#8b1a1a"),
    ("kolor", "Radio Kolor", "Internetowe", "Ogólnopolskie", "https://stream.rcs.revma.com/zbq79057xd3vv", "#f29200"),
    ("yanosik", "Radio Yanosik", "Internetowe", "Ogólnopolskie", "https://stream.rcs.revma.com/7vhveccrnquvv", "#2a7de1"),
    ("wnet", "Radio Wnet", "Internetowe", "Informacje i publicystyka", "https://media.wnet.fm/wnet.fm", "#a31621"),
    ("republika", "Radio Republika", "Internetowe", "Informacje i publicystyka", "https://ssl-1.radiotvrepublika.pl:12698/stream", "#c8102e"),
    ("maryja", "Radio Maryja", "Internetowe", "Informacje i publicystyka", "http://51.68.135.155/stream", "#2f5fa7"),
    ("smoothjazz", "SmoothJazz.com.pl", "Internetowe", "Jazz i spokojne", "https://bcast.vigormultimedia.com:48888/sjcompl320mp3", "#33658a"),
    ("elstacja", "EL-Stacja", "Internetowe", "Jazz i spokojne", "http://radio.el-stacja.pl:8000/elstacja320mp3", "#334e68"),
    ("yanosik90", "Radio Yanosik 90's", "Internetowe", "Taneczne", "https://stream.rcs.revma.com/v4d29stdpbpwv", "#2a7de1"),
    ("yanosikedm", "Radio Yanosik EDM", "Internetowe", "Taneczne", "https://stream.rcs.revma.com/s4exa6c6y33vv", "#2a7de1"),
    ("discopartydp", "DiscoParty.pl Disco Polo", "Disco i dance", "Disco polo", "https://s1.slotex.pl/shoutcast/7432/stream", "#d81b60"),
    ("discoparty", "DiscoParty.pl Disco Impreza", "Disco i dance", "Disco polo", "https://s3.slotex.pl/shoutcast/7046/stream", "#d81b60"),
    ("discoparty90", "Disco Party Lata 90.", "Disco i dance", "Disco i italo", "https://s3.slotex.pl:7170/stream", "#d81b60"),
    ("discoradio", "Disco Radio", "Disco i dance", "Disco i italo", "https://stream.rcs.revma.com/cvswvmyewzzuv", "#8e24aa"),
    ("italo4you", "Italo4you", "Disco i dance", "Disco i italo", "https://ssl-1.radiohost.pl:8018/stream", "#009246"),
    ("mirage", "Radio Mirage Italo Dance", "Disco i dance", "Disco i italo", "https://ssl-1.radiohost.pl:9569/stream", "#00838f"),
    ("top80", "Radio TOP80", "Disco i dance", "Disco i italo", "https://top80.pl:8000/listen.mp3", "#ad1457"),
    ("radioparty", "RadioParty Kanał Główny", "Disco i dance", "Klubowe i elektroniczne", "https://s2.radioparty.pl:8015/stream", "#1565c0"),
    ("partymix", "RadioParty DJ Mixes", "Disco i dance", "Klubowe i elektroniczne", "https://djmixes.radioparty.pl:8035/", "#1565c0"),
    ("partytrance", "RadioParty Trance", "Disco i dance", "Klubowe i elektroniczne", "https://trance.radioparty.pl:8015/", "#1565c0"),
    ("cmp3", "RadioCmp3 Muzyka klubowa", "Disco i dance", "Klubowe i elektroniczne", "https://s.radiocmp3.eu/stream256", "#4527a0"),
    ("cmp3edm", "RadioCmp3 EDM", "Disco i dance", "Klubowe i elektroniczne", "https://s.radiocmp3.eu/edm256", "#4527a0"),
    ("clubbeat", "Radio ClubBeat", "Disco i dance", "Klubowe i elektroniczne", "https://play.clubbeat.eu/listen/club_beat/radio.mp3", "#283593"),
    ("bielsko", "Radio Bielsko", "Lokalne", "Śląsk i Zagłębie", "https://stream.rcs.revma.com/062uq3z3kwzuv", "#c62828"),
    ("radio90", "Radio 90", "Lokalne", "Śląsk i Zagłębie", "http://streams.radio90.pl:8000/radio90_128kbps_stereo.mp3", "#ef6c00"),
    ("express", "Radio Express", "Lokalne", "Śląsk i Zagłębie", "https://stream.rcs.revma.com/yx6cub73kwzuv", "#0277bd"),
    ("silesia", "Radio Silesia", "Lokalne", "Śląsk i Zagłębie", "http://s1.slotex.pl:7926/;", "#fbc02d"),
    ("piekary", "Radio Piekary", "Lokalne", "Śląsk i Zagłębie", "https://stream.rcs.revma.com/0rg0mztk33bwv", "#1976d2"),
    ("em", "Radio eM", "Lokalne", "Śląsk i Zagłębie", "http://194.181.177.253:8000/;", "#6a1b9a"),
    ("jura", "Radio Jura", "Lokalne", "Śląsk i Zagłębie", "https://srv1.streamradiowy.eu/radiojura", "#2e7d32"),
    ("wasze", "Wasze Radio FM", "Lokalne", "Inne miasta", "https://sluchaj.link:5443/wasze", "#00695c"),
    ("hit", "Radio HIT", "Lokalne", "Inne miasta", "https://mpc.my-control-panel.eu/stream/radiohit", "#d84315"),
    ("superfm", "Super FM", "Lokalne", "Inne miasta", "https://stream.super.fm:8443/superfm.mp3", "#c2185b"),
    ("muzyczne", "Muzyczne Radio", "Lokalne", "Inne miasta", "https://stream3.technologicznie.net/muzyczne_radio_192.mp3", "#5e35b1"),
    ("kaszebe", "Radio Kaszëbë", "Lokalne", "Inne miasta", "http://x.radiokaszebe.pl:9000/;", "#f9a825"),
    ("warszawa", "Radio Warszawa", "Lokalne", "Inne miasta", "https://stream2.technologicznie.net/radio_warszawa.mp3", "#ad8b00"),
    ("luz", "Akademickie Radio LUZ", "Lokalne", "Studenckie", "https://stream.radioluz.pl:8443/luz_hifi.mp3", "#e53935"),
    ("kampus", "Radio Kampus", "Lokalne", "Studenckie", "http://193.0.98.66:8005/;", "#00897b"),
    ("afera", "Radio Afera", "Lokalne", "Studenckie", "https://radio.afera.com.pl/afera128.mp3", "#f4511e"),
    ("centrum", "Akademickie Radio Centrum", "Lokalne", "Studenckie", "https://radio.centrum.fm/live", "#3949ab"),
    ("sar", "Radio SAR", "Lokalne", "Studenckie", "https://stream.radiosar.pl/hdmain.mp3", "#1e88e5"),
    ("paradise", "Radio Paradise", "Świat", "Muzyka różna", "https://stream.radioparadise.com/mp3-192", "#37474f"),
    ("paradise_mellow", "Radio Paradise Mellow", "Świat", "Muzyka różna", "https://stream.radioparadise.com/mellow-192", "#37474f"),
    ("paradise_rock", "Radio Paradise Rock", "Świat", "Muzyka różna", "https://stream.radioparadise.com/rock-192", "#37474f"),
    ("fip", "FIP (Francja)", "Świat", "Muzyka różna", "https://icecast.radiofrance.fr/fip-midfi.mp3", "#e2007a"),
    ("kexp", "KEXP Seattle", "Świat", "Muzyka różna", "https://kexp.streamguys1.com/kexp160.aac", "#f5a623"),
    ("swisspop", "Radio Swiss Pop", "Świat", "Muzyka różna", "https://stream.srg-ssr.ch/m/rsp/mp3_128", "#d32f2f"),
    ("swissjazz", "Radio Swiss Jazz", "Świat", "Jazz i klasyka", "https://stream.srg-ssr.ch/m/rsj/mp3_128", "#d32f2f"),
    ("swissclassic", "Radio Swiss Classic", "Świat", "Jazz i klasyka", "https://stream.srg-ssr.ch/m/rsc_de/mp3_128", "#d32f2f"),
    ("fipjazz", "FIP Jazz", "Świat", "Jazz i klasyka", "https://icecast.radiofrance.fr/fipjazz-midfi.mp3", "#e2007a"),
    ("jazz24", "Jazz24", "Świat", "Jazz i klasyka", "https://knkx-live-a.edge.audiocdn.com/6285_128k", "#0d47a1"),
    ("soma_groove", "SomaFM Groove Salad", "Świat", "SomaFM", "https://ice1.somafm.com/groovesalad-128-mp3", "#558b2f"),
    ("soma_drone", "SomaFM Drone Zone", "Świat", "SomaFM", "https://ice1.somafm.com/dronezone-128-mp3", "#558b2f"),
    ("soma_lush", "SomaFM Lush", "Świat", "SomaFM", "https://ice1.somafm.com/lush-128-mp3", "#558b2f"),
    ("soma_secret", "SomaFM Secret Agent", "Świat", "SomaFM", "https://ice1.somafm.com/secretagent-128-mp3", "#558b2f"),
    ("soma_80", "SomaFM Underground 80s", "Świat", "SomaFM", "https://ice1.somafm.com/u80s-128-mp3", "#558b2f"),
    ("soma_indie", "SomaFM Indie Pop Rocks", "Świat", "SomaFM", "https://ice1.somafm.com/indiepop-128-mp3", "#558b2f"),
    ("bbcws", "BBC World Service", "Świat", "Informacyjne", "https://stream.live.vc.bbcmedia.co.uk/bbc_world_service", "#b71c1c"),
    ("dlf", "Deutschlandfunk", "Świat", "Informacyjne", "https://st01.sslstream.dlf.de/dlf/01/128/mp3/stream.mp3", "#0d47a1"),
]

# Polskie Radio nadaje MP3 bez szyfrowania; przegladarka otwarta przez https potrzebuje adresu HLS
HLS = {
    "pr1": "https://stream11.polskieradio.pl/pr1/pr1.sdp/playlist.m3u8",
    "pr2": "https://stream12.polskieradio.pl/pr2/pr2.sdp/playlist.m3u8",
    "pr3": "https://stream13.polskieradio.pl/pr3/pr3.sdp/playlist.m3u8",
    "pr4": "https://stream14.polskieradio.pl/pr4/pr4.sdp/playlist.m3u8",
    "pr24": "https://stream15.polskieradio.pl/pr24/pr24.sdp/playlist.m3u8",
    "prkier": "https://stream10.polskieradio.pl/prk/rdk.sdp/playlist.m3u8",
}

# siec i kategoria starszych wpisow (EUROZET, OTHER) wedlug ich grupy
OLD_NET = {
    "Radio Eska": ("Eska i VOX", "Eska"), "VOX FM": ("Eska i VOX", "VOX FM"), "Mega Radio": ("Lokalne", "Śląsk i Zagłębie"),
    "Radio 357": ("Internetowe", "Ogólnopolskie"), "Złote Przeboje": ("Złote Przeboje i TOK FM", "Złote Przeboje"),
}
NETS = ["RMF", "Grupa ZET", "Eska i VOX", "Złote Przeboje i TOK FM", "Polskie Radio", "Internetowe", "Disco i dance", "Lokalne", "Świat"]

# RMF: najpierw glowne anteny i gatunki, na koncu zestawienia (Popularne, Polecane, W pracy), ktore powtarzaja te same stacje
RMF_MAIN = ["RMF FM", "RMF MAXX", "RMF Classic", "RADIO RMF24"]
RMF_ORDER = ["Główne", "Polska muzyka", "Pop", "Rock", "Dekady", "Impreza", "R&B / Hip hop", "Odprężenie", "Muzyka klasyczna", "Muzyka świata", "Listy przebojów", "Okazja", "RMF MAXX w miastach", "FRESH"]
RMF_LAST = ["Pozostałe", "Popularne", "Polecane", "W pracy"]


# stacje na platformie Revma: tytuł z publicznego API Revma (tak robi strona radiomega.pl); id strumienia z adresu
REVMA = {"mega": "q18ty3qhwzzuv", "r357": "an1ugyygzk8uv"}


def other_stations() -> list[dict[str, Any]]:
    """Eska, VOX FM i Mega Radio w tym samym formacie co RMF ON."""
    return [
        {"id": f"pl_{sid}", "name": name, "provider": prov, "net": OLD_NET[group][0], "groups": ["Eska Rock" if sid == "eska_rock" else OLD_NET[group][1]], "logo": None, "color": color, "mp3": url, "aac": None,
         "meta": "revma" if sid in REVMA else "icy", "revma": REVMA.get(sid)}
        for sid, name, group, prov, url, color in OTHER
    ] + [
        {"id": f"pl_{sid}", "name": name, "provider": net, "net": net, "groups": [cat], "logo": None, "color": color, "mp3": url, "aac": None, "hls": HLS.get(sid), "meta": "icy"}
        for sid, name, net, cat, url, color in MORE
    ]


def eurozet_stations() -> list[dict[str, Any]]:
    """Stacje Eurozet jako słowniki w tym samym formacie co RMF ON."""
    out = []
    for sid, name, group, url, color in EUROZET:
        out.append(
            {
                "id": f"eurozet_{sid}",
                "name": name,
                "provider": "Eurozet",
                "net": "Grupa ZET",
                "groups": [group],
                "logo": None,
                "color": color,
                "mp3": url,
                "aac": None,
                "meta": "icy",
            }
        )
    return out


def parse_rmfon(data: dict[str, Any]) -> list[dict[str, Any]]:
    """Zamienia odpowiedź app.txt z RMF ON na listę stacji."""
    cats = [c for c in data.get("categories", []) if c.get("ids") and c.get("id") != "wszystkie-stacje"]
    by_id: dict[int, list[str]] = {}
    for c in cats:
        for i in c["ids"]:
            by_id.setdefault(int(i), []).append(c["name"])
    out = []
    for s in data.get("stations", []):
        if not (s.get("mp3") or s.get("aac")) or not (s.get("name") or "").strip():
            continue
        sid = int(s["id"])
        out.append(
            {
                "id": f"rmfon_{sid}",
                "rid": sid,
                "name": s["name"],
                "provider": "RMF ON",
                "net": "RMF",
                "groups": (["Główne"] if s["name"].strip() in RMF_MAIN else []) + (by_id.get(sid) or _rmf_rest(s["name"].strip())),
                "logo": s.get("defaultart"),
                "color": "#e4002b",
                "mp3": s.get("mp3"),
                "aac": s.get("aac"),
                "slug": s.get("slug"),
                "meta": "rmfon",
            }
        )
    return out


def _rmf_rest(name: str) -> list[str]:
    """Kategoria stacji, ktorej RMF ON nie przypisal do zadnej."""
    if name in RMF_MAIN:
        return []
    if name.startswith("RMF MAXX ") and not name.endswith(("FEAT", "Festival")):
        return ["RMF MAXX w miastach"]
    if name.startswith("FRESH "):
        return ["FRESH"]
    if "classic" in name.lower():
        return ["Muzyka klasyczna"]
    return ["Pozostałe"]


def group_order(stations: list[dict[str, Any]], rmf_categories: list[str]) -> list[dict[str, Any]]:
    """Sieci w kolejnosci NETS, a w kazdej jej kategorie: [{name, provider}], provider = siec."""
    out: list[dict[str, Any]] = []
    for net in NETS:
        cats = list(dict.fromkeys(g for s in stations if s["net"] == net for g in s["groups"]))
        if net == "RMF":
            mid = [c for c in rmf_categories if c not in RMF_ORDER and c not in RMF_LAST]
            cats = [c for c in RMF_ORDER + mid + RMF_LAST if c in cats]
        out += [{"name": c, "provider": net} for c in cats]
    return out
