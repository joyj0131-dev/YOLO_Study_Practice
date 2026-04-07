from ultralytics import YOLO

if __name__ == '__main__':
    model = YOLO('yolov8n.pt') 
 
    model.train(
        data=r'surface-defect-detection-1\data.yaml', 
        epochs=50,
        imgsz=640,
        batch=16,
        project='yolov8n_surface_defect_results_datachange',
        name="train_ver1",
        device=0,     
        workers=0     
    )