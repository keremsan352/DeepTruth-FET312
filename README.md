# DeepTruth: Sahte yüzleri sıfırdan CNN mi, aktarım öğrenmesi mi daha iyi yakalar?

FET312 Derin Öğrenme final projesi, Topkapı Üniversitesi, Dr. Yıldız Karadayı.

| Ekip üyesi | Öğrenci no | Katkı |
|---|---|---|
| Mustafa Kerem San | 24040301010 | Veri hattı, temel model, A modeli ve testi, benzer kopya kontrolü |
| Hamza Taha Çelik | 24040301006 | B1, B2 ve B3 modelleri ve testi, hata analizi |

**Rapor:** [PDF](MustafaKeremSan_24040301010_HamzaTahaCelik_24040301006_DeepTruth_FET312_ProjectReport.pdf) · **Sunum:** [PowerPoint](MustafaKeremSan_24040301010_HamzaTahaCelik_24040301006_DeepTruth_FET312_Presentation.pptx) · **Video:** [YouTube](https://youtu.be/mkU9I3t8N4c), [MP4](MustafaKeremSan_24040301010_HamzaTahaCelik_24040301006_DeepTruth_FET312_Presentation.mp4)

**Araştırma sorusu:** ImageNet'te önceden eğitilmiş ResNet-18, StyleGAN ile üretilmiş sahte yüzleri aynı veriyle sıfırdan eğitilen bir CNN'den daha doğru tespit eder mi ve bu fark eğitim verisi azaldıkça (%100, %10, %1) nasıl değişir?

## Sonuç

Test doğruluğu, 3 tohumun ortalaması ± standart sapma (lojistik regresyon tek çalıştırma):

| Model | Eğitilebilir parametre | %1 veri | %10 veri | %100 veri |
|---|---|---|---|---|
| Lojistik regresyon | 1.025 | 0,657 | 0,728 | 0,759 |
| A: sıfırdan CNN | 389.890 | 0,631 ± 0,025 | 0,774 ± 0,041 | 0,935 ± 0,025 |
| B1: yalnız başlık | 1.026 | 0,709 ± 0,001 | 0,746 ± 0,005 | 0,764 ± 0,001 |
| B2: kısmi ince ayar | 8.394.754 | 0,752 ± 0,001 | 0,853 ± 0,005 | 0,959 ± 0,008 |
| **B3: tam ince ayar** | 11.177.538 | **0,760 ± 0,002** | **0,891 ± 0,011** | **0,988 ± 0,002** |

B3 her veri miktarında en iyi modeldir. A'ya farkı %100 veride 5,4 puan, az veride 12–13 puandır. Tohum bazında bütün sonuçlar: [`sonuclar/tum_sonuclar.csv`](sonuclar/tum_sonuclar.csv).

![Veri miktarına göre test doğruluğu](sonuclar/veri_miktari_grafigi.png)

## Nasıl çalıştırılır?

Not defterleri Google Colab'da **numara sırasıyla** çalıştırılır. Her biri kendi ihtiyacını Google Drive'ınızdaki `MyDrive/deeptruth` klasöründen okur ve çıktısını oraya yazar.

1. Aşağıdaki tablodan 1 numarayı açın, *Çalışma zamanı > Tümünü çalıştır* deyin ve Drive iznini verin.
2. 2–9 için çalışma zamanı türünün **T4 GPU** olduğunu kontrol edin, sonra sırayla çalıştırın.

| No | İçerik | Donanım, yaklaşık süre | `MyDrive/deeptruth` içindeki çıktı | |
|---|---|---|---|---|
| 1 | Veri hattı ve temel model | CPU, ~15 dk | `listeler/`, `temel/`, `deeptruth_ortak.py`, `yuz128.zip` | [Colab'da aç](https://colab.research.google.com/github/keremsan352/DeepTruth-FET312/blob/main/not_defterleri/MustafaKeremSan_24040301010_HamzaTahaCelik_24040301006_DeepTruth_FET312_1.ipynb) |
| 2 | A modeli: sıfırdan CNN (9 eğitim) | T4, ~1,5 saat | `A/` | [Colab'da aç](https://colab.research.google.com/github/keremsan352/DeepTruth-FET312/blob/main/not_defterleri/MustafaKeremSan_24040301010_HamzaTahaCelik_24040301006_DeepTruth_FET312_2.ipynb) |
| 3 | B1: yalnız başlık (9 eğitim) | T4, ~1,5 saat | `B1/` | [Colab'da aç](https://colab.research.google.com/github/keremsan352/DeepTruth-FET312/blob/main/not_defterleri/MustafaKeremSan_24040301010_HamzaTahaCelik_24040301006_DeepTruth_FET312_3.ipynb) |
| 4 | B2: kısmi ince ayar (9 eğitim) | T4, ~1,5 saat | `B2/` | [Colab'da aç](https://colab.research.google.com/github/keremsan352/DeepTruth-FET312/blob/main/not_defterleri/MustafaKeremSan_24040301010_HamzaTahaCelik_24040301006_DeepTruth_FET312_4.ipynb) |
| 5 | B3: tam ince ayar (9 eğitim) | T4, ~1 saat 45 dk | `B3/` | [Colab'da aç](https://colab.research.google.com/github/keremsan352/DeepTruth-FET312/blob/main/not_defterleri/MustafaKeremSan_24040301010_HamzaTahaCelik_24040301006_DeepTruth_FET312_5.ipynb) |
| 6 | A ve temel modellerin test sonucu | T4, ~6 dk | `test/sonuclar_test.csv` | [Colab'da aç](https://colab.research.google.com/github/keremsan352/DeepTruth-FET312/blob/main/not_defterleri/MustafaKeremSan_24040301010_HamzaTahaCelik_24040301006_DeepTruth_FET312_6.ipynb) |
| 7 | B modellerinin test sonucu | T4, ~10 dk | `test/test_sonuclari.csv` | [Colab'da aç](https://colab.research.google.com/github/keremsan352/DeepTruth-FET312/blob/main/not_defterleri/MustafaKeremSan_24040301010_HamzaTahaCelik_24040301006_DeepTruth_FET312_7.ipynb) |
| 8 | Hata analizi (A ve B3) | T4, ~2 dk | `hata_analizi/` | [Colab'da aç](https://colab.research.google.com/github/keremsan352/DeepTruth-FET312/blob/main/not_defterleri/MustafaKeremSan_24040301010_HamzaTahaCelik_24040301006_DeepTruth_FET312_8.ipynb) |
| 9 | Benzer kopya kontrolü | T4 | `benzer_kopya/` | [Colab'da aç](https://colab.research.google.com/github/keremsan352/DeepTruth-FET312/blob/main/not_defterleri/MustafaKeremSan_24040301010_HamzaTahaCelik_24040301006_DeepTruth_FET312_9.ipynb) |

Süreler Colab'da T4 ile yapılan çalıştırmaya dayanır ve oturuma göre değişir. 2 numarada 8 denemelik ayar araması yorum satırı hâlindedir; yeniden çalıştırmak için `#` işaretlerini kaldırın.

Bütün modeller [`deeptruth_ortak.py`](deeptruth_ortak.py) dosyasındaki aynı veri okuma, dönüşüm, tahmin ve metrik kodunu kullanır. Bu dosyayı 1 numaralı not defteri kendisi oluşturur; burada okunması için duruyor.

## Veri

[140k Real and Fake Faces](https://www.kaggle.com/datasets/xhlulu/140k-real-and-fake-faces) (Kaggle, xhlulu): 70.000 gerçek yüz (NVIDIA FFHQ) ve 70.000 StyleGAN yüzü. Hazır bölünme 100.000 eğitim, 20.000 doğrulama ve 20.000 test görüntüsüdür.

- Veri seti depoya konmamıştır. 1 numaralı not defteri `kagglehub` ile kendisi indirir. İndirme Kaggle girişi isterse not defteri giriş penceresini açar.
- Model ağırlıkları da depoda yoktur; 2–5 numaralı not defterleri yeniden üretir. ResNet-18'in ImageNet ağırlıklarını `torchvision` indirir.
- Etiket: `hedef` = 1 sahte, 0 gerçek.
- FFHQ CC BY-NC-SA 4.0, sahte yüz kaynağı CC BY-NC 4.0 lisanslıdır.
- Testteki 10.000 sahte yüzün 3.154'ünün eğitim kümesinde çok benzeri vardır. Bu, hazır veri setinden gelir; etkisi raporun 9.3 bölümünde ölçülmüştür.

## Deney ayarları

| | A | B |
|---|---|---|
| Girdi | 128×128 RGB, ImageNet normalleştirmesi | aynı |
| Optimizasyon | Adam, 3e-4 | Adam, B1 1e-3, B2 ve B3 1e-4 |
| Yığın boyutu | 64 | 64 |
| Bütçe | en fazla 10 epoch, doğrulama kaybında sabır 3 | aşama başına aynı |
| Tohumlar | 0, 1, 2 | 0, 1, 2 |

B2 ve B3, aynı veri miktarı ve tohumla eğitilmiş B1 modelinden başlar. Alt kümeler tohum 42 ile seçilmiştir. Ayar ve model seçimi doğrulama kümesine göre yapılmıştır; test kümesi hiçbir seçimde kullanılmamıştır.

## Ortam ve yeniden çalıştırma

Yukarıdaki sonuçlar ve rapordaki sayılar Kaggle'da, Tesla T4 ile yapılan ilk eğitimlerdendir. 1–8 numaralı not defterleri 31 Aralık 2026 – 1 Ocak 2027'de Google Colab'da (Tesla T4; 1 numara CPU) baştan sona yeniden çalıştırılmıştır. Depodaki not defterlerinde **bu yeniden çalıştırmanın** çıktıları görünür, bu yüzden sayılar rapordakilerden biraz farklıdır. Colab'daki test doğrulukları:

| Model | %1 veri | %10 veri | %100 veri |
|---|---|---|---|
| Lojistik regresyon | 0,657 | 0,728 | 0,759 |
| A: sıfırdan CNN | 0,631 ± 0,025 | 0,777 ± 0,029 | 0,950 ± 0,008 |
| B1: yalnız başlık | 0,709 ± 0,001 | 0,746 ± 0,005 | 0,764 ± 0,001 |
| B2: kısmi ince ayar | 0,751 ± 0,001 | 0,852 ± 0,005 | 0,960 ± 0,002 |
| B3: tam ince ayar | 0,760 ± 0,002 | 0,887 ± 0,008 | 0,990 ± 0,001 |

B3 yine her veri miktarında en iyi modeldir. Aynı tohumla bile küçük farklar çıkması beklenir, çünkü kütüphane sürümleri ve çalışma ortamı farklıdır. [`requirements.txt`](requirements.txt) bu Colab ortamının sürümlerini verir. 9 numaralı not defterindeki çıktılar Kaggle çalıştırmasındandır.

## Kaynaklar

- T. Karras, S. Laine ve T. Aila, "A style-based generator architecture for generative adversarial networks," CVPR, 2019.
- K. He, X. Zhang, S. Ren ve J. Sun, "Deep residual learning for image recognition," CVPR, 2016.
- xhlulu, "140k Real and Fake Faces," Kaggle.
- B. Tunguz, "1 Million Fake Faces," Kaggle.
- PyTorch, torchvision `ResNet18_Weights.IMAGENET1K_V1`.

Tam kaynakça rapordadır.
