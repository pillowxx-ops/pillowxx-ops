#!/usr/bin/env python3
"""Profil README'si için piksel görselleri üretir (afiş, başlıklar, istatistik kartı).

Yalnızca standart kütüphaneyi kullanır. Yazılar gömülü 5x7 piksel yazı tipiyle,
dikdörtgenlerden çizilir; bu yüzden dışarıdan yazı tipi ya da servis gerekmez.

Kullanım:  GITHUB_TOKEN=... python3 scripts/pixel.py
"""
import json
import math
import os
import random
import urllib.request

LOGIN = os.environ.get("PROFIL_KULLANICI", "pillowxx-ops")
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "assets")

AD = "BUĞRA CAN"
SELAM = "MERHABA, BEN"
SATIRLAR = [
    "YBS ÖĞRENCİSİ @ MKÜ",
    "SİBER GÜVENLİK MERAKLISI",
    "YAZILIM GELİŞTİRİYORUM",
    "YAPAY ZEKA İLE ARAÇLAR",
]
BASLIKLAR = {
    "projeler": "PROJELERİM",
    "istatistik": "İSTATİSTİKLER",
    "english": "IN ENGLISH",
}

# ---------------------------------------------------------------- renkler
TEMALAR = {
    "dark": {
        "gok": ["#1a1c2c", "#20264a", "#29366f"],
        "cerceve": "#566c86",
        "yildiz": ["#f4f4f4", "#94b0c2"],
        "isik": "#ffcd75",
        "bulut": "#333c57",
        "tepe": "#333c57",
        "zemin": "#257179",
        "cim": "#38b764",
        "agac": "#38b764",
        "govde": "#5d275d",
        "selam": "#73eff7",
        "ad": "#f4f4f4",
        "golge": "#3b5dc9",
        "yazi": "#ffcd75",
        "kart": "#1a1c2c",
        "sayi": "#f4f4f4",
        "etiket": "#94b0c2",
        "ikon": "#ffcd75",
        "baslik": "#73eff7",
        "isaret": "#ffcd75",
        "diller": ["#41a6f6", "#ffcd75", "#a7f070", "#ef7d57", "#b13e53"],
        "diger": "#566c86",
    },
    "light": {
        "gok": ["#41a6f6", "#73eff7", "#c4f3f8"],
        "cerceve": "#333c57",
        "yildiz": [],
        "isik": "#ffcd75",
        "bulut": "#f4f4f4",
        "tepe": "#257179",
        "zemin": "#38b764",
        "cim": "#a7f070",
        "agac": "#257179",
        "govde": "#5d275d",
        "selam": "#29366f",
        "ad": "#1a1c2c",
        "golge": "#f4f4f4",
        "yazi": "#5d275d",
        "kart": "#f4f4f4",
        "sayi": "#1a1c2c",
        "etiket": "#566c86",
        "ikon": "#ef7d57",
        "baslik": "#3b5dc9",
        "isaret": "#ef7d57",
        "diller": ["#3b5dc9", "#ef7d57", "#38b764", "#b13e53", "#5d275d"],
        "diger": "#94b0c2",
    },
}

# ---------------------------------------------------------------- yazı tipi
GLYPHS = {
    "A": ".###./#...#/#...#/#####/#...#/#...#/#...#",
    "B": "####./#...#/#...#/####./#...#/#...#/####.",
    "C": ".###./#...#/#..../#..../#..../#...#/.###.",
    "D": "####./#...#/#...#/#...#/#...#/#...#/####.",
    "E": "#####/#..../#..../####./#..../#..../#####",
    "F": "#####/#..../#..../####./#..../#..../#....",
    "G": ".###./#...#/#..../#.###/#...#/#...#/.###.",
    "H": "#...#/#...#/#...#/#####/#...#/#...#/#...#",
    "I": "###/.#./.#./.#./.#./.#./###",
    "J": "..###/...#./...#./...#./...#./#..#./.##..",
    "K": "#...#/#..#./#.#../##.../#.#../#..#./#...#",
    "L": "#..../#..../#..../#..../#..../#..../#####",
    "M": "#...#/##.##/#.#.#/#.#.#/#...#/#...#/#...#",
    "N": "#...#/##..#/#.#.#/#..##/#...#/#...#/#...#",
    "O": ".###./#...#/#...#/#...#/#...#/#...#/.###.",
    "P": "####./#...#/#...#/####./#..../#..../#....",
    "Q": ".###./#...#/#...#/#...#/#.#.#/#..#./.##.#",
    "R": "####./#...#/#...#/####./#.#../#..#./#...#",
    "S": ".####/#..../#..../.###./....#/....#/####.",
    "T": "#####/..#../..#../..#../..#../..#../..#..",
    "U": "#...#/#...#/#...#/#...#/#...#/#...#/.###.",
    "V": "#...#/#...#/#...#/#...#/#...#/.#.#./..#..",
    "W": "#...#/#...#/#...#/#.#.#/#.#.#/##.##/#...#",
    "X": "#...#/#...#/.#.#./..#../.#.#./#...#/#...#",
    "Y": "#...#/#...#/.#.#./..#../..#../..#../..#..",
    "Z": "#####/....#/...#./..#../.#.../#..../#####",
    "0": ".###./#...#/#..##/#.#.#/##..#/#...#/.###.",
    "1": "..#../.##../..#../..#../..#../..#../.###.",
    "2": ".###./#...#/....#/...#./..#../.#.../#####",
    "3": "####./....#/....#/.###./....#/....#/####.",
    "4": "...#./..##./.#.#./#..#./#####/...#./...#.",
    "5": "#####/#..../####./....#/....#/#...#/.###.",
    "6": ".###./#..../#..../####./#...#/#...#/.###.",
    "7": "#####/....#/...#./..#../..#../..#../..#..",
    "8": ".###./#...#/#...#/.###./#...#/#...#/.###.",
    "9": ".###./#...#/#...#/.####/....#/....#/.###.",
    " ": ".../.../.../.../.../.../...",
    ".": "././././././/#".replace("//", "/"),
    ",": "../../../../../.#/#.",
    ":": "./#/./././#/.",
    "-": ".../.../.../###/.../.../...",
    "_": "...../...../...../...../...../...../#####",
    "/": "....#/...#./...#./..#../.#.../.#.../#....",
    "%": "##..#/##.#./...#./..#../.#.../.#.##/#..##",
    "+": ".../.../.#./###/.#./.../...",
    "!": "#/#/#/#/#/./#",
    "#": ".#.#./.#.#./#####/.#.#./#####/.#.#./.#.#.",
    "@": ".###./#...#/#.###/#.#.#/#.###/#..../.####",
    "?": ".###./#...#/....#/...#./..#../...../..#..",
    ">": "#..../##.../###../####./###../##.../#....",
}
GLYPHS = {k: v.split("/") for k, v in GLYPHS.items()}
ISARETLER = {
    "Ç": ("C", "cengel"), "Ş": ("S", "cengel"), "İ": ("I", "nokta"),
    "Ü": ("U", "ikinokta"), "Ö": ("O", "ikinokta"), "Ğ": ("G", "kavis"),
}

IKONLAR = {
    "commit": "...#.../...#.../.#####./.#...#./.#####./...#.../...#...",
    "repo": "###..../#######/#.....#/#.....#/#.....#/#.....#/#######",
    "surum": "#####../######./#######/######./#####../#....../#......",
    "yildiz": "...#.../...#.../#######/.#####./..###../.##.##./#.....#",
    "dil": "......./..#.#../.#...#./#.....#/.#...#./..#.#../.......",
}
IKONLAR = {k: v.split("/") for k, v in IKONLAR.items()}


def harf_pikselleri(ch):
    """Bir harfin (x, y) piksellerini ve genişliğini döndürür."""
    taban, isaret = ISARETLER.get(ch, (ch, None))
    satirlar = GLYPHS.get(taban, GLYPHS["?"])
    w = len(satirlar[0])
    pts = [(x, y) for y, r in enumerate(satirlar) for x, c in enumerate(r) if c == "#"]
    orta = w // 2
    if isaret == "nokta":
        pts.append((orta, -2))
    elif isaret == "ikinokta":
        pts += [(1, -2), (w - 2, -2)]
    elif isaret == "kavis":
        pts += [(x, -2) for x in range(1, w - 1)]
    elif isaret == "cengel":
        pts += [(orta, 7), (orta - 1, 8)]
    return pts, w


def seritler(pts):
    """Yan yana pikselleri yatay şeritlerde birleştirir: [x, y, uzunluk]."""
    out = []
    for x, y in sorted(set(pts), key=lambda p: (p[1], p[0])):
        if out and out[-1][1] == y and out[-1][0] + out[-1][2] == x:
            out[-1][2] += 1
        else:
            out.append([x, y, 1])
    return out


def desen_kutulari(satirlar, x, y, olcek=1):
    pts = [(px, py) for py, r in enumerate(satirlar) for px, c in enumerate(r) if c == "#"]
    return [(x + px * olcek, y + py * olcek, n * olcek, olcek) for px, py, n in seritler(pts)]


def yazi_genisligi(s, olcek=1):
    return max(sum(harf_pikselleri(c)[1] + 1 for c in s) - 1, 0) * olcek


def harf_kutulari(s, x, y, olcek=1):
    """Her harf için (kutular, x, genişlik) listesi."""
    out, cx = [], x
    for ch in s:
        pts, w = harf_pikselleri(ch)
        kutular = [(cx + px * olcek, y + py * olcek, n * olcek, olcek) for px, py, n in seritler(pts)]
        out.append((kutular, cx, w * olcek))
        cx += (w + 1) * olcek
    return out


def yazi_kutulari(s, x, y, olcek=1):
    return [k for kutular, _, _ in harf_kutulari(s, x, y, olcek) for k in kutular]


# ---------------------------------------------------------------- tuval
class Tuval:
    """Birim kare ızgarası üzerinde dikdörtgen katmanları; SVG olarak yazılır."""

    def __init__(self, w, h, birim, baslik):
        self.w, self.h, self.birim, self.baslik = w, h, birim, baslik
        self.katmanlar = []  # (renk, kutular, ek_ozellik, ic_svg, onizlemede_ciz)

    def ciz(self, renk, kutular, ozellik="", ic="", onizleme=True):
        kutular = [k for k in kutular if k[2] > 0 and k[3] > 0]
        if kutular:
            self.katmanlar.append((renk, kutular, ozellik, ic, onizleme))

    def kutu(self, renk, x, y, w, h):
        self.ciz(renk, [(x, y, w, h)])

    def cerceve(self, zemin, kenar):
        """Köşeleri kırpık piksel çerçeve; zemin None ise yalnızca kenar çizilir."""
        w, h = self.w, self.h
        if zemin:
            self.kutu(zemin, 1, 1, w - 2, h - 2)
        self.ciz(kenar, self.kenar_kutulari())

    def kenar_kutulari(self):
        w, h = self.w, self.h
        return [(2, 0, w - 4, 1), (2, h - 1, w - 4, 1), (0, 2, 1, h - 4), (w - 1, 2, 1, h - 4),
                (1, 1, 1, 1), (w - 2, 1, 1, 1), (1, h - 2, 1, 1), (w - 2, h - 2, 1, 1)]

    def svg(self):
        b = self.birim
        parts = [
            '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" '
            'shape-rendering="crispEdges" role="img" aria-label="%s">'
            % (self.w, self.h, self.w * b, self.h * b, self.baslik),
            "<title>%s</title>" % self.baslik,
        ]
        for renk, kutular, ozellik, ic, _ in self.katmanlar:
            d = "".join("M%d %dh%dv%dh-%dz" % (x, y, w, h, w) for x, y, w, h in kutular)
            parts.append('<path fill="%s"%s d="%s"%s' % (
                renk, (" " + ozellik) if ozellik else "", d, (">" + ic + "</path>") if ic else "/>"))
        parts.append("</svg>")
        return "\n".join(parts) + "\n"


def sayi(v):
    """Animasyon zamanları için kısa ondalık gösterim."""
    return ("%.4f" % v).rstrip("0").rstrip(".") or "0"


# ---------------------------------------------------------------- afiş
DAIRE = ["..###..", ".#####.", "#######", "#######", "#######", ".#####.", "..###.."]
BULUT = ["..####....", ".########.", "##########"]


def afis(tema):
    t = TEMALAR[tema]
    W, H, ZEMIN = 168, 56, 49
    tv = Tuval(W, H, 5, "Merhaba, ben Buğra Can")
    rnd = random.Random(7)

    # gökyüzü
    for (y0, y1), renk in zip([(1, 20), (20, 34), (34, H - 1)], t["gok"]):
        tv.kutu(renk, 1, y0, W - 2, y1 - y0)

    selam_x = (W - yazi_genisligi(SELAM)) // 2
    ad_x = (W - yazi_genisligi(AD, 2)) // 2
    yasak = [  # yıldızların girmeyeceği yazı alanları (x0, y0, x1, y1)
        (selam_x - 2, 3, W - selam_x + 2, 14),
        (ad_x - 2, 10, W - ad_x + 3, 32),
        (8, 31, W - 8, 44),
        (143, 2, 157, 14),
    ]

    # yıldızlar; birkaçı göz kırpar
    if t["yildiz"]:
        sabit = {c: [] for c in t["yildiz"]}
        kirpan = []
        adet = 0
        while adet < 46:
            x, y = rnd.randrange(3, W - 3), rnd.randrange(3, 40)
            if any(a <= x <= c and b <= y <= d for a, b, c, d in yasak):
                continue
            adet += 1
            if adet % 6 == 0:
                kirpan.append((x, y))
            else:
                sabit[rnd.choice(t["yildiz"])].append((x, y, 1, 1))
        for renk, kutular in sabit.items():
            tv.ciz(renk, kutular)
        for i, (x, y) in enumerate(kirpan):
            sure = 2.4 + (i % 4) * 0.7
            tv.ciz(t["yildiz"][0], [(x, y, 1, 1)], ic=(
                '<animate attributeName="opacity" values="1;0.15;1" dur="%ss" begin="%ss" '
                'repeatCount="indefinite"/>' % (sayi(sure), sayi(i * 0.37))))

    # ay ya da güneş
    tv.ciz(t["isik"], desen_kutulari(DAIRE, 147, 4))
    if tema == "dark":
        tv.ciz(t["gok"][0], desen_kutulari(DAIRE[1:6], 150, 3))
    else:
        tv.ciz(t["isik"], [(150, 2, 1, 1), (150, 12, 1, 1), (145, 7, 1, 1), (155, 7, 1, 1),
                           (146, 3, 1, 1), (154, 3, 1, 1), (146, 11, 1, 1), (154, 11, 1, 1)])

    # bulutlar
    for x, y in [(9, 6), (139, 21), (20, 24)]:
        tv.ciz(t["bulut"], desen_kutulari(BULUT, x, y))

    # arka tepeler
    tepeler = []
    for x in range(1, W - 1):
        yuk = int(round(2.5 + 1.6 * math.sin(x / 11.0) + 1.1 * math.sin(x / 4.7 + 1.3)))
        yuk = max(0, min(5, yuk))
        if yuk:
            tepeler.append((x, ZEMIN - yuk, 1, yuk))
    tv.ciz(t["tepe"], tepeler)

    # ağaçlar
    yaprak, govde = [], []
    for cx, buyuk in [(7, 1), (15, 0), (29, 1), (44, 0), (118, 0), (133, 1), (148, 0), (158, 1)]:
        katlar = [1, 3, 3, 5, 5] if buyuk else [1, 3, 5]
        ust = ZEMIN - 2 - len(katlar)
        for i, gen in enumerate(katlar):
            yaprak.append((cx - gen // 2, ust + i, gen, 1))
        govde.append((cx, ZEMIN - 2, 1, 2))
    tv.ciz(t["agac"], yaprak)
    tv.ciz(t["govde"], govde)

    # zemin ve çimen
    tv.kutu(t["zemin"], 1, ZEMIN, W - 2, H - 1 - ZEMIN)
    tv.kutu(t["cim"], 1, ZEMIN, W - 2, 1)
    tv.ciz(t["cim"], [(x, ZEMIN - 1, 1, 1) for x in range(3, W - 3) if rnd.random() < 0.16])
    tv.ciz(t["cim"], [(rnd.randrange(3, W - 4), rnd.randrange(ZEMIN + 2, H - 2), 2, 1) for _ in range(14)])

    # yazılar
    tv.ciz(t["selam"], yazi_kutulari(SELAM, selam_x, 5))
    tv.ciz(t["golge"], yazi_kutulari(AD, ad_x + 1, 17, 2))
    tv.ciz(t["ad"], yazi_kutulari(AD, ad_x, 16, 2))

    # daktilo efekti: satırlar sırayla harf harf yazılır, sonra silinir
    DILIM = 4.5
    toplam = DILIM * len(SATIRLAR)
    for i, satir in enumerate(SATIRLAR):
        bas = i * DILIM
        x0 = (W - yazi_genisligi(satir)) // 2
        harfler = harf_kutulari(satir, x0, 34)
        n = len(harfler)
        adim = min(0.07, 1.4 / n)
        ac = [bas + 0.2 + k * adim for k in range(n)]
        kapa = [bas + DILIM - 0.9 + (n - 1 - k) * 0.03 for k in range(n)]
        for k, (kutular, _, _) in enumerate(harfler):
            tv.ciz(t["yazi"], kutular, 'opacity="0"', (
                '<animate attributeName="opacity" calcMode="discrete" dur="%ss" repeatCount="indefinite" '
                'values="0;1;0" keyTimes="0;%s;%s"/>' % (sayi(toplam), sayi(ac[k] / toplam), sayi(kapa[k] / toplam))),
                onizleme=(i == 0))
        # imleç
        konum = [(0.0, x0)] + [(ac[k], harfler[k][1] + harfler[k][2] + 1) for k in range(n)]
        konum += [(kapa[k], harfler[k][1]) for k in range(n - 1, -1, -1)]
        gorunur = [(0.0, 0)] if bas > 0 else []
        gorunur.append((bas, 1))
        if bas + DILIM < toplam:
            gorunur.append((bas + DILIM, 0))
        anim = (
            '<animateTransform attributeName="transform" type="translate" calcMode="discrete" dur="%ss" '
            'repeatCount="indefinite" values="%s" keyTimes="%s"/>'
            '<animate attributeName="opacity" calcMode="discrete" dur="%ss" repeatCount="indefinite" '
            'values="%s" keyTimes="%s"/>' % (
                sayi(toplam), ";".join("%d 0" % (x - x0) for _, x in konum),
                ";".join(sayi(z / toplam) for z, _ in konum),
                sayi(toplam), ";".join(str(v) for _, v in gorunur),
                ";".join(sayi(z / toplam) for z, _ in gorunur)))
        tv.ciz(t["ad"], [(x0, 34, 2, 7)], 'opacity="0"', anim, onizleme=False)

    tv.ciz(t["cerceve"], tv.kenar_kutulari())
    return tv


# ---------------------------------------------------------------- başlık
def baslik(metin, tema):
    t = TEMALAR[tema]
    gen = 8 + yazi_genisligi(metin)
    tv = Tuval(gen, 13, 4, metin)
    tv.ciz(t["isaret"], yazi_kutulari(">", 0, 3))
    tv.ciz(t["baslik"], yazi_kutulari(metin, 8, 3))
    tv.ciz(t["baslik"], [(x, 12, 2, 1) for x in range(0, gen - 1, 4)])
    return tv


# ---------------------------------------------------------------- veri
def sorgu(q, degiskenler):
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if not token:
        raise SystemExit("GITHUB_TOKEN gerekli")
    istek = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": q, "variables": degiskenler}).encode(),
        headers={"Authorization": "bearer " + token, "User-Agent": "pixel-profile"},
    )
    with urllib.request.urlopen(istek, timeout=30) as yanit:
        veri = json.load(yanit)
    if veri.get("errors"):
        raise SystemExit("GitHub API hatası: %s" % veri["errors"])
    return veri["data"]


def veri_topla():
    kimlik = sorgu("query($l:String!){user(login:$l){id}}", {"l": LOGIN})["user"]["id"]
    d = sorgu(
        """query($l:String!,$id:ID!){user(login:$l){
          repositories(first:100,ownerAffiliations:OWNER,isFork:false,privacy:PUBLIC){nodes{
            name stargazerCount releases{totalCount}
            languages(first:10,orderBy:{field:SIZE,direction:DESC}){edges{size node{name}}}
            defaultBranchRef{target{... on Commit{history(author:{id:$id}){totalCount}}}}
          }}}}""",
        {"l": LOGIN, "id": kimlik},
    )
    # profil reposu (kullanıcı adıyla aynı) sayılmaz: içinde otomatik güncellemeler var
    repolar = [r for r in d["user"]["repositories"]["nodes"] if r["name"].lower() != LOGIN.lower()]
    diller = {}
    for r in repolar:
        for e in r["languages"]["edges"]:
            diller[e["node"]["name"]] = diller.get(e["node"]["name"], 0) + e["size"]
    return {
        "commit": sum(r["defaultBranchRef"]["target"]["history"]["totalCount"]
                      for r in repolar if r["defaultBranchRef"]),
        "repo": len(repolar),
        "surum": sum(r["releases"]["totalCount"] for r in repolar),
        "yildiz": sum(r["stargazerCount"] for r in repolar),
        # payı %1'in altında kalan diller (tek satırlık başlatıcılar vb.) gösterilmez
        "diller": [kv for kv in sorted(diller.items(), key=lambda kv: -kv[1])
                   if kv[1] * 100 >= sum(diller.values())],
    }


# ---------------------------------------------------------------- istatistik kartı
def kart(v, tema):
    t = TEMALAR[tema]
    W, H, KENAR = 280, 62, 8
    tv = Tuval(W, H, 3, "GitHub istatistikleri")
    tv.cerceve(t["kart"], t["cerceve"])

    bloklar = [("commit", "COMMIT", v["commit"]), ("repo", "REPO", v["repo"]), ("surum", "SÜRÜM", v["surum"])]
    if v["yildiz"] > 0:
        bloklar.append(("yildiz", "YILDIZ", v["yildiz"]))
    else:
        bloklar.append(("dil", "DİL", len(v["diller"])))
    blok_gen = (W - 2 * KENAR) // len(bloklar)
    for i, (ikon, etiket, deger) in enumerate(bloklar):
        x = KENAR + i * blok_gen
        tv.ciz(t["ikon"], desen_kutulari(IKONLAR[ikon], x, 9, 2))
        tv.ciz(t["sayi"], yazi_kutulari(str(deger), x + 18, 8, 2))
        tv.ciz(t["etiket"], yazi_kutulari(etiket, x + 18, 26))

    # dil çubuğu
    toplam = sum(b for _, b in v["diller"]) or 1
    ilk = v["diller"][:4]
    dilimler = [(ad.upper(), b, t["diller"][i]) for i, (ad, b) in enumerate(ilk)]
    kalan = toplam - sum(b for _, b in ilk)
    if kalan > 0:
        dilimler.append(("DİĞER", kalan, t["diger"]))
    cubuk = W - 2 * KENAR
    x = KENAR
    for i, (ad, b, renk) in enumerate(dilimler):
        gen = (KENAR + cubuk - x) if i == len(dilimler) - 1 else max(2, round(cubuk * b / toplam))
        tv.kutu(renk, x, 39, gen, 5)
        x += gen

    x = KENAR
    for ad, b, renk in dilimler:
        metin = "%s %%%d" % (ad, max(1, round(100 * b / toplam)))
        gen = 8 + yazi_genisligi(metin)
        if x + gen > W - KENAR:
            break
        tv.kutu(renk, x, 50, 5, 5)
        tv.ciz(t["etiket"], yazi_kutulari(metin, x + 8, 49))
        x += gen + 10
    return tv


# ---------------------------------------------------------------- çıktı
def hepsi(v):
    out = {}
    for tema in TEMALAR:
        out["banner-%s.svg" % tema] = afis(tema)
        out["stats-%s.svg" % tema] = kart(v, tema)
        for ad, metin in BASLIKLAR.items():
            out["heading-%s-%s.svg" % (ad, tema)] = baslik(metin, tema)
    return out


def main():
    v = veri_topla()
    os.makedirs(OUT, exist_ok=True)
    for ad, tv in hepsi(v).items():
        with open(os.path.join(OUT, ad), "w", encoding="utf-8", newline="\n") as f:
            f.write(tv.svg())
    print("veri:", json.dumps(v, ensure_ascii=False))


if __name__ == "__main__":
    main()
