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


# stacje na platformie Revma: tytuł z publicznego API Revma (tak robi strona radiomega.pl); id strumienia z adresu
REVMA = {"mega": "q18ty3qhwzzuv", "r357": "an1ugyygzk8uv"}


def other_stations() -> list[dict[str, Any]]:
    """Eska, VOX FM i Mega Radio w tym samym formacie co RMF ON."""
    return [
        {"id": f"pl_{sid}", "name": name, "provider": prov, "groups": [group], "logo": None, "color": color, "mp3": url, "aac": None,
         "meta": "revma" if sid in REVMA else "icy", "revma": REVMA.get(sid)}
        for sid, name, group, prov, url, color in OTHER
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
        if not (s.get("mp3") or s.get("aac")):
            continue
        sid = int(s["id"])
        out.append(
            {
                "id": f"rmfon_{sid}",
                "rid": sid,
                "name": s["name"],
                "provider": "RMF ON",
                "groups": by_id.get(sid, []),
                "logo": s.get("defaultart"),
                "color": "#e4002b",
                "mp3": s.get("mp3"),
                "aac": s.get("aac"),
                "slug": s.get("slug"),
                "meta": "rmfon",
            }
        )
    return out


def group_order(stations: list[dict[str, Any]], rmf_categories: list[str]) -> list[dict[str, Any]]:
    """Kolejność grup do kart: najpierw Eurozet, potem kategorie RMF ON w kolejności serwisu."""
    groups: list[dict[str, Any]] = []
    for g in dict.fromkeys(g for s in stations if s["provider"] == "Eurozet" for g in s["groups"]):
        groups.append({"name": g, "provider": "Eurozet"})
    for prov in ("Eska", "Mega Radio", "Radio 357", "Złote Przeboje"):
        for g in dict.fromkeys(g for s in stations if s["provider"] == prov for g in s["groups"]):
            groups.append({"name": g, "provider": prov})
    for g in rmf_categories:
        if any(g in s["groups"] for s in stations):
            groups.append({"name": g, "provider": "RMF ON"})
    return groups
