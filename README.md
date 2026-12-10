# Yapay Sinir Ağı Motorları (C++ & Python)

Temel yapay sinir ağı öğrenme kurallarını sıfırdan **C++** ile geliştirip önce konsolda, ardından **Python (Tkinter + Matplotlib)** tabanlı bir grafik arayüzle görselleştirdiğim çalışma deposu.

## İlerleme Durumu

- [x] **Tek Katmanlı Algılayıcı (Single-Layer Perceptron)** — 2B noktalar, değişken örnek sayısı, AND/XOR testleri
- [x] **Delta Öğrenme Kuralı (Delta Learning Rule)** — Sürekli aktivasyon fonksiyonu (bipolar sigmoid) ve türev tabanlı ağırlık güncelleme
- [x] **Tek Katmanlı Çok Sınıflı Ağ (Multi-Class)** — Dinamik sınıf sayısı (2–5 sınıf) için karar bölgeleri ayırma
- [x] **Arayüz Entegrasyonu (GUI)** — C++ DLL motorunun Python (`ctypes`) köprüsüyle bağlanması, hata grafiği ve karar yüzeyi görselleştirmesi
- [x] **Çok Katmanlı Algılayıcı (MLP)** — Doğrusal olarak ayrılamayan problemler (XOR vb.) ve regresyon için geriye yayılım (Backpropagation)
- [ ] **Regresyon**

## Ekran Görüntüleri

### Arayüz Başlangıç Ekranı
![Arayüz Başlangıç](images/1.png)

### 2 Sınıflı Doğrusal Sınıflandırma ve Hata Grafiği
![2 Sınıflı Sınıflandırma](images/2.png)

### 3 Sınıflı Karar Bölgeleri
![3 Sınıflı Karar Bölgeleri](images/3.png)

## Klasör Yapısı

- `engines/` — Öğrenme kurallarının ilk saf C++ konsol prototipleri.
- `engines_v2/` — Dinamik çok sınıflı C++ DLL motoru ve Python Tkinter/Matplotlib arayüzü.
- `images/` — Arayüz ve test sonuçlarına ait ekran görüntüleri.

## Çalışma Mantığı ve Kullanım Notu

Hesaplama yükü tamamen **C++ DLL** tarafında, görselleştirme ve kullanıcı etkileşimi ise **Python** tarafında yürütülür:

- C++ motorundaki `delta_rule` (eğitim) ve `test_point` (ileri besleme / tahmin) fonksiyonları `extern "C" __declspec(dllexport)` ile dışa aktarılır.
- Python tarafı `ctypes.CDLL` üzerinden bu kütüphaneyi yükler; piksel koordinatlarını matematiksel düzleme çevirip `100.0` ile normalize ettikten sonra `[x, y, 1.0]` (bias dahil) formatında motora gönderir.

### Nasıl Çalıştırılır?

1. `engines_v2/` içindeki C++ DLL projesini Visual Studio'da **x64** olarak derleyin (`Ctrl + Shift + B`).
2. `arayuz.py` dosyasındaki `DLL_YOLU` satırını kendi derlediğiniz `.dll` dosyasının yoluna göre güncelleyin.
3. Gerekli Python kütüphanesini kurun ve arayüzü başlatın:
   ```bash
   pip install matplotlib
   python arayuz.py
   ```
4. **Kullanım Akışı:**
   - Sağ panelden **Sınıf Sayısı** ve **Örnek Etiketi** seçip tuvale tıklayarak veri noktaları ekleyin.
   - **Process → Training** ile ağı eğitin ve sağdaki **Error Rate** grafiğini izleyin.
   - **Process → Testing** ile tüm düzlemin karar bölgelerini (ve 2 sınıflıda karar sınırını) çizdirin.
   - Yeni deneme için **File → Reset** kullanın.
