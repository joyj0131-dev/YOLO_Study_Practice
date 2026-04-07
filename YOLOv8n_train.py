from ultralytics import YOLO

if __name__ == '__main__':
    model = YOLO(r'runs\detect\surface_defect_results\train_ver1\weights\last.pt')  # 원래는 YOLO('yolov8n.pt')로 시작했지만, 중간에 훈련을 멈추고 다시 시작했기때문에
                                                                        # 중간 세이브 파일부터 시작
 
    model.train(
        resume=True, # 훈련을 이어서 할 땐 resume=True로 설정
        data=r'surface-defect-detection-1\data.yaml', 
        epochs=50,
        imgsz=640,
        batch=16,
        project='surface_defect_results',
        name="train_ver1",
        device=0,     
        workers=0     
    )