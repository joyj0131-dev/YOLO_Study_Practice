from roboflow import Roboflow
import os
from dotenv import load_dotenv

load_dotenv()

my_api_key = os.getenv('ROBOFLOW_API')
rf = Roboflow(api_key=my_api_key)               # api키 보안을 위해 env 파일로 관리

project = rf.workspace("youngjins-workspace-encov").project("surface-defect-detection-urfdl-qrdk2")
version = project.version(1)
dataset = version.download("yolov8")