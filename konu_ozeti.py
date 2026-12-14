import csv
from collections import defaultdict
from pathlib import Path

katalog_yolu = Path("hazir_veriler") / "veri_katalogu.csv"
ozet = defaultdict(lambda: {"dosya_sayisi": 0, "toplam_satir": 0})

with open(katalog_yolu, mode="r", encoding="utf-8", errors="replace") as f:
    for satir in csv.DictReader(f):
        konu = (satir.get("konu") or "Belirsiz").strip()
        satir_sayisi = int(satir.get("satir_sayisi") or 0)
        ozet[konu]["dosya_sayisi"] += 1
        ozet[konu]["toplam_satir"] += satir_sayisi

print(f"{'Konu':<32} | {'Dosya':>5} | {'Toplam Satir':>12}")
print("-" * 55)
for konu, deger in ozet.items():
    print(f"{konu:<32} | {deger['dosya_sayisi']:>5} | {deger['toplam_satir']:>12}")