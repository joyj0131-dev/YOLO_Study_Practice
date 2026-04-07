from roboflow import Roboflow
import os
from dotenv import load_dotenv

load_dotenv()
my_api_key = os.getenv('ROBOFLOW_API')
rf = Roboflow(api_key=my_api_key) 
project = rf.workspace("youngjins-workspace-encov").project("surface-defect-detection-urfdl-teib8")
version = project.version(1)
dataset = version.download("yolov8")
print(f'데이터다운로드 완료 : {dataset.location}')