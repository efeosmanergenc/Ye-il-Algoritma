# 🌿 Yeşil Algoritma — COP31 İklim Veri & Analiz Platformu

Bu depo, COP31 iklim hedefleri doğrultusunda hazırlanan temizlenmiş veri setlerini, tema katalogunu, veri işleme betiklerini ve geliştirme sürecinin yapay zekâ iş akışı günlüğünü (`PROMPT_BOOK.md`) içerir.

## 📁 Klasör ve Dosya Yapısı

* `temiz_veriler/`: Boş hücreleri `"Eksik"` olarak doldurulmuş, arayüz ve görselleştirme geliştirmesinde doğrudan kullanılmaya hazır temiz CSV veri setleri.
* `veri_katalogu.csv`: Veri setlerinin hangi temaya ait olduğunu ve temel yapı bilgilerini tutan katalog dosyası.
* `*.py`: Veri toplama, inceleme, kataloglama, konu özeti ve temizleme işlemleri için yazılan Python betikleri (`verileri_topla.py`, `verileri_ozetle.py`, `katalog_olustur.py`, `konu_ozeti.py`, `veri_incele.py`, `verileri_temizle.py`).
* `PROMPT_BOOK.md`: Projede kullanılan temel yapay zekâ istemlerinin ve doğrulamaların kronolojik kaydı.

## 🌍 Kapsanan 5 Tema

1. **Kentsel Isı Adası**
2. **Sel ve Taşkın**
3. **Kuraklık ve Su Stresi**
4. **Deniz Seviyesinin Yükselmesi**
5. **İnsanlara Etkisi**

## 🖥️ Arayüz (Front-End) Geliştirme Notları

* Arayüz bileşenlerini geliştirirken öncelikle `veri_katalogu.csv` üzerinden tema/dosya eşleştirmesini okuyup `temiz_veriler/` altındaki CSV dosyalarına bağlanabilirsiniz.
* Eksik değerler temizleme adımında `"Eksik"` olarak standartlaştırıldığı için grafik ve filtreleme kurgularında bu değeri hesaba katmak `NaN` veya tip hatalarını önler.