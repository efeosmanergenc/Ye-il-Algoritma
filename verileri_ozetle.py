import csv
from pathlib import Path

klasor = Path("hazir_veriler")
csv_dosyalari = sorted(klasor.glob("*.csv"))

print(f"Toplam CSV sayisi: {len(csv_dosyalari)}\n")
for dosya in csv_dosyalari:
    with open(dosya, mode="r", encoding="utf-8", errors="replace") as f:
        satir_sayisi = sum(1 for _ in f) - 1
        f.seek(0)
        ilk_satir = next(csv.reader(f), [])
    print(f"- {dosya.name} | Satir: {max(satir_sayisi, 0)} | Sutunlar: {', '.join(ilk_satir[:8])}")