from ultralytics import YOLO

model = YOLO(r'runs\detect\surface_defect_results\train_ver1\weights\best.pt')
test_image = r'surface-defect-detection-1\test\images\20241220_165629_jpg.rf.00d27376b1a47e5659839333f755a707.jpg'
results = model.predict(source=test_image, save=True)