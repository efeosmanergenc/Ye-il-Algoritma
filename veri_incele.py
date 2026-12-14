import csv
from pathlib import Path

klasor = Path("hazir_veriler")

for dosya in sorted(klasor.glob("veri_*.csv")):
    with open(dosya, mode="r", encoding="utf-8", errors="replace") as f:
        okuyucu = list(csv.reader(f))
    if not okuyucu:
        print(f"- {dosya.name}: BOS DOSYA")
        continue
    baslik = okuyucu[0]
    govde = okuyucu[1:]
    bos_hucre = sum(1 for satir in govde for hucre in satir if str(hucre).strip() == "")
    print(f"- {dosya.name} | Satir: {len(govde)} | Sutun: {len(baslik)} | Bos hucre: {bos_hucre}")