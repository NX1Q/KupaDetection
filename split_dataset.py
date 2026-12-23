
import random
import shutil
from pathlib import Path

# Veri setinin ana klasörü
dataset_dir = Path("dataset")

# Mevcut Roboflow eğitim verileri
images_dir = dataset_dir / "train" / "images"
labels_dir = dataset_dir / "train" / "labels"

# Desteklenen görsel uzantıları
image_extensions = [".jpg", ".jpeg", ".png", ".webp"]

# Klasör kontrolü
if not images_dir.exists() or not labels_dir.exists():
    raise FileNotFoundError(
        "dataset/train/images veya dataset/train/labels klasörü bulunamadı!"
    )

# Görselleri bul
images = [
    p for p in images_dir.iterdir()
    if p.is_file() and p.suffix.lower() in image_extensions
]

if not images:
    raise ValueError("Eğitim klasöründe görsel bulunamadı!")

# Bütün görsellerin etiketleri var mı kontrol et
missing_labels = [
    image for image in images
    if not (labels_dir / (image.stem + ".txt")).exists()
]

if missing_labels:
    print("Etiketi bulunamayan görseller:")
    for image in missing_labels:
        print(image.name)
    raise FileNotFoundError("Eksik etiketler var. İşlem durduruldu.")

# Rastgele karıştır
random.seed(42)
random.shuffle(images)

# Verileri böl
total = len(images)
train_end = int(total * 0.80)
val_end = int(total * 0.90)

splits = {
    "train_split": images[:train_end],
    "valid": images[train_end:val_end],
    "test": images[val_end:]
}

# Önceki oluşturulmuş çıktı klasörlerini temizle
for split_name in splits:
    output_dir = dataset_dir / split_name
    if output_dir.exists():
        shutil.rmtree(output_dir)

# Görselleri ve etiketleri kopyala
for split_name, split_images in splits.items():
    out_images = dataset_dir / split_name / "images"
    out_labels = dataset_dir / split_name / "labels"

    out_images.mkdir(parents=True, exist_ok=True)
    out_labels.mkdir(parents=True, exist_ok=True)

    for image_path in split_images:
        label_path = labels_dir / (image_path.stem + ".txt")

        shutil.copy2(image_path, out_images / image_path.name)
        shutil.copy2(label_path, out_labels / label_path.name)

    print(f"{split_name}: {len(split_images)} görsel")

print("\nToplam görsel:", total)
print("Veri seti başarıyla bölündü!")
