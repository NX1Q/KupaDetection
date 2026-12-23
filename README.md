# Kupa Tespiti - YOLOv8

Python ve YOLOv8 kullanılarak geliştirilmiş, fotoğraflardaki kupaları otomatik olarak tespit eden bir yapay zekâ projesidir.

## Proje Hakkında

Bu projede, Roboflow üzerinden hazırlanan özel bir veri seti kullanılarak YOLOv8 nesne tespit modeli eğitilmiştir.

Eğitilen model, fotoğraflardaki kupaları tespit eder ve etrafına sınırlayıcı kutu çizerek gösterir.

## Kullanılan Teknolojiler

- Python 3.12
- YOLOv8
- Ultralytics
- PyTorch
- OpenCV
- Roboflow

## Model Eğitimi

Model aşağıdaki parametrelerle eğitilmiştir:

- Model: YOLOv8n
- Eğitim süresi: 100 epoch
- Görüntü boyutu: 640
- Batch size: 8
- Sınıf sayısı: 1 (kupa)

## Model Performansı

Doğrulama sonuçları:

| Metrik | Sonuç |
|---|---:|
| Precision | 0.996 |
| Recall | 0.846 |
| mAP50 | 0.842 |
| mAP50-95 | 0.834 |

Not: Doğrulama veri seti 11 görselden oluşmaktadır. Bu nedenle sonuçlar daha geniş bir veri setiyle tekrar değerlendirilmelidir.

## Kurulum

Projeyi bilgisayarınıza indirin:

```bash
git clone GITHUB_DEPO_BAGLANTISI
```

Proje klasörüne girin:

```bash
cd KupaDetection
```

Gerekli kütüphaneleri yükleyin:

```bash
pip install -r requirements.txt
```

## Modeli Çalıştırma

Proje klasörüne `test_kupa.jpg` isimli bir fotoğraf ekleyin.

Ardından şu komutu çalıştırın:

```bash
python test.py
```

Eğitilmiş modelin ağırlıkları `weights/best.pt` dosyasında bulunmaktadır.

## Proje Dosya Yapısı

```text
KupaDetection/
│
├── dataset/
│   └── data.yaml
│
├── weights/
│   └── best.pt
│
├── train.py
├── test.py
├── split_dataset.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Geliştirici

Bu proje, bilgisayarlı görü ve derin öğrenme alanlarında kişisel gelişim amacıyla geliştirilmiştir.


## Modelin Tespit Örneği

Modelimiz test görselindeki kupayı başarıyla tespit etmiştir.

![Kupa Tespit Sonucu](sonuclar/kupa_tespiti.jpg)