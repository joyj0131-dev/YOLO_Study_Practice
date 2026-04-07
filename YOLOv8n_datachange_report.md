# YOLO 표면 결함 탐지 3차 학습 결과 보고서

## 1. 실험 환경 및 주요 변경 사항
 **사용 모델:** YOLOv8 Nano (`yolov8n.pt`)
* **학습 환경:** * OS: Windows
  * GPU: NVIDIA GeForce RTX 3060
  * Framework: PyTorch (CUDA 12.1 환경으로 재구축)
* **주요 변경 사항:** 1,2차 학습 실패의 원인이었던 '라벨링 불량 데이터셋'을 전면 폐기하고, 검증된 새로운 데이터셋으로 교체하여 재학습을 진행함.

## 2. 3차 학습 전반적 결과 (대폭 개선)
> **최종 정확도(mAP50): 약 43% (0.43)** 달성 (1차 대비 비약적 상승)

* `results.csv` 분석 결과, 학습 초반부터 Box Loss와 Cls Loss가 안정적으로 감소하며 모델이 정상적인 특징(Feature) 학습을 시작했음을 확인.
* 라벨링 노이즈가 제거됨에 따라, 모델이 결함과 정상 표면을 확실히 구분하기 시작함.

![3차 학습 결과 그래프](runs\detect\yolov8n_surface_defect_results_datachange\train_ver1\results.png)

## 3. 혼동 행렬(Confusion Matrix) 상세 분석
전체적인 정확도는 상승했으나, 결함의 종류(Class)에 따라 인식률의 편차가 크게 나타남.

![혼동 행렬 분석](runs\detect\yolov8n_surface_defect_results_datachange\train_ver1\confusion_matrix.png)

**[세부 분석]**
1. **탐지 우수 항목 (면적형 결함):**
   * `patches`(49%), `pitted_surface`(38%)
   * 표면이 넓게 파이거나 얼룩진 형태는 AI가 비교적 뚜렷하게 인식함.
2. **탐지 취약 항목 (선형/미세 결함):**
   * `crazing`(미세 균열, 8%), `scratches`(긁힘, 20%)
   * **원인:** 해당 결함들을 결함이 아닌 '배경(Background)'으로 오인하는 비율(False Negative)이 각각 92%, 80%로 매우 높음. 얇은 선 형태의 결함이 배경의 원래 질감과 섞여 구분이 안 되는 한계 발생.

## 4. 결론 및 4차 개선 계획
데이터셋 교체를 통해 학습 정상화에는 성공했으나, '미세 결함(선형 결함)'에 대한 탐지 능력을 끌어올려야 하는 과제가 남음.

**[Next Step: 미세 결함 탐지율 향상 전략]**
1. **데이터 증강(Data Augmentation):** Roboflow에서 이미지 대비(Contrast)와 선명도(Sharpen)를 극대화하여 얇은 스크래치가 도드라지게 전처리.
2. **하이퍼파라미터 튜닝:** 미세한 특징을 더 오래 학습할 수 있도록 `epochs`를 150으로 늘리고, `patience`, `cos_lr` 등의 옵션을 추가하여 3차 모델 훈련(파인튜닝) 진행.