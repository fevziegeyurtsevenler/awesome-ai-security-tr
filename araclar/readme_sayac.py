#!/usr/bin/env python3
"""README'deki bölüm tablosunun "Kaynak" sütununu dosyalardaki gerçek
girdi sayısıyla eşitler.

Toplam kaynak rozeti dinamik (site her yayında rozet.json üretir), bu yüzden
elle tutulması gereken tek sayı tablodaki bölüm sayıları. Katkıcıların PR'da
README'ye dokunması gerekmez; küratör merge sonrası bunu koşturur.

Kullanım:  python3 araclar/readme_sayac.py          # yalnız farkları göster
           python3 araclar/readme_sayac.py --yaz    # README'yi güncelle
"""

import pathlib
import re
import subprocess
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from bicim import girdi_ayristir  # noqa: E402

KOK = pathlib.Path(__file__).resolve().parent.parent
README = KOK / "README.md"
SATIR_RE = re.compile(r"^(\| \d{2} \| \[[^\]]+\]\(kaynaklar/(?P<dosya>[0-9]{2}-[a-z0-9-]+\.md)\) \|[^|]*\| )(?P<sayi>\d+)( \|)$")


def gercek_sayilar():
    return {
        f.name: sum(1 for s in f.read_text(encoding="utf-8").split("\n") if girdi_ayristir(s))
        for f in sorted((KOK / "kaynaklar").glob("*.md"))
    }


def farklar():
    gercek = gercek_sayilar()
    sonuc = []
    for satir in README.read_text(encoding="utf-8").split("\n"):
        m = SATIR_RE.match(satir)
        if m and m["dosya"] in gercek and int(m["sayi"]) != gercek[m["dosya"]]:
            sonuc.append((m["dosya"], int(m["sayi"]), gercek[m["dosya"]]))
    return sonuc


BASLA = "<!-- son-eklenenler:basla -->"
BITIR = "<!-- son-eklenenler:bitir -->"
GIRDI_URL_RE = re.compile(r"^\+- \[(?P<ad>.+?)\]\((?P<url>[^)]+)\) — ")


def son_eklenenler(adet=8):
    """Her URL'nin listeye İLK girdiği commit tarihine göre en yeni girdiler.

    Bölümler arası taşıma veya açıklama düzeltmesi bir girdiyi "yeni" yapmaz:
    tarih, URL'nin geçmişte ilk göründüğü andır. Tam git geçmişi gerekir
    (küratör yerelde koşturur; CI'daki shallow checkout'ta bu blok güncellenmez).
    """
    try:
        log = subprocess.run(
            ["git", "log", "--reverse", "--format=@@%cs", "-p", "--unified=0", "--", "kaynaklar"],
            cwd=KOK, capture_output=True, text=True, timeout=60, check=True).stdout
    except (OSError, subprocess.SubprocessError):
        return None
    ilk, tarih = {}, None
    for satir in log.split("\n"):
        if satir.startswith("@@") and re.fullmatch(r"@@\d{4}-\d{2}-\d{2}", satir):
            tarih = satir[2:]
            continue
        m = GIRDI_URL_RE.match(satir)
        if m and tarih:
            ilk.setdefault(m["url"].strip(), tarih)
    mevcut = []
    for f in sorted((KOK / "kaynaklar").glob("*.md")):
        bolum = next((s[2:].strip() for s in f.read_text(encoding="utf-8").split("\n") if s.startswith("# ")), f.stem)
        for s in f.read_text(encoding="utf-8").split("\n"):
            g = girdi_ayristir(s)
            if g and g["url"] in ilk:
                mevcut.append((ilk[g["url"]], g["ad"], g["url"], f.name, f"{f.name[:2]} · {bolum}"))
    mevcut.sort(key=lambda x: x[0], reverse=True)
    return mevcut[:adet]


def son_eklenenler_blogu():
    liste = son_eklenenler()
    if liste is None:
        return None
    satirlar = [BASLA]
    for tarih, ad, url, dosya, bolum in liste:
        satirlar.append(f"- `{tarih}` [{ad}]({url}) — [{bolum}](kaynaklar/{dosya})")
    satirlar.append(BITIR)
    return "\n".join(satirlar)


def yaz():
    gercek = gercek_sayilar()

    def degistir(m):
        return f"{m.group(1)}{gercek.get(m['dosya'], m['sayi'])}{m.group(4)}"

    satirlar = [SATIR_RE.sub(degistir, s) for s in README.read_text(encoding="utf-8").split("\n")]
    metin = "\n".join(satirlar)
    blok = son_eklenenler_blogu()
    if blok and BASLA in metin and BITIR in metin:
        metin = re.sub(re.escape(BASLA) + r".*?" + re.escape(BITIR), lambda _: blok, metin, flags=re.S)
    README.write_text(metin, encoding="utf-8")


if __name__ == "__main__":
    f = farklar()
    for dosya, eski, yeni in f:
        print(f"{dosya}: README {eski} → gerçek {yeni}")
    if "--yaz" in sys.argv:
        yaz()
        print("README güncellendi (bölüm sayıları + son eklenenler).")
    elif not f:
        print("README tablosu güncel.")
