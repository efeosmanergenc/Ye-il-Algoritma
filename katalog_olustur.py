import csv
from pathlib import Path

klasor = Path("hazir_veriler")
cikti_dosyasi = klasor / "veri_katalogu.csv"

konu_kurallari = [
    ("Kentsel Isı Adası", ["heat_island", "uhi", "weather", "hava_kalitesi", "air"]),
    ("Sel ve Taşkın", ["flood", "pluvial", "rain"]),
    ("Kuraklık ve Su Stresi", ["water", "freshwater", "drought", "stress"]),
    ("Deniz Seviyesinin Yükselmesi", ["sea_level", "coastal", "submergence", "resilience"]),
    ("İnsanlara Etkisi", ["health", "tuberculosis", "rivers_health", "multihealth", "metadata", "nigeria_climate"]),
]

def konu_bul(dosya_adi):
    ad = dosya_adi.lower()
    for konu, anahtarlar in konu_kurallari:
        if any(k in ad for k in anahtarlar):
            return konu
    return "İncelenecek"

satirlar = []
for dosya in sorted(klasor.glob("*.csv")):
    if dosya.name == "veri_katalogu.csv":
        continue
    with open(dosya, mode="r", encoding="utf-8", errors="replace") as f:
        satir_sayisi = max(sum(1 for _ in f) - 1, 0)
        f.seek(0)
        ilk_satir = next(csv.reader(f), [])
    satirlar.append({
        "dosya_adi": dosya.name,
        "konu": konu_bul(dosya.name),
        "satir_sayisi": satir_sayisi,
        "sutun_sayisi": len(ilk_satir),
        "ilk_sutunlar": " | ".join(ilk_satir[:6]),
    })

with open(cikti_dosyasi, mode="w", newline="", encoding="utf-8") as f:
    yazici = csv.DictWriter(
        f,
        fieldnames=["dosya_adi", "konu", "satir_sayisi", "sutun_sayisi", "ilk_sutunlar"],
    )
    yazici.writeheader()
    yazici.writerows(satirlar)

print(f"Katalog olusturuldu: {cikti_dosyasi} ({len(satirlar)} dosya)")