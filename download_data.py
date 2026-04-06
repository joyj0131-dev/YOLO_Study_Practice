from roboflow import Roboflow
rf = Roboflow(api_key="HDF1sUsIiufrmK0Mlrbj")
project = rf.workspace("youngjins-workspace-encov").project("surface-defect-detection-urfdl-qrdk2")
version = project.version(1)
dataset = version.download("yolov8")