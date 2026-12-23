from ultralytics import YOLO

model = YOLO("runs/detect/runs/kupa_yolov8n/weights/best.pt")

results = model.predict(
    source="test_kupa.jpg",
    conf=0.25,
    save=True
)

print("Kupa tespiti tamamlandı!")

for result in results:
    print("Sonuç görselinin konumu:", result.save_dir)