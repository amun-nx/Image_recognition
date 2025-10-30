from ultralytics import YOLO

model = YOLO('yolo11n.pt')  # load a pretrained YOLOv11n model

results = model.train(data='data.yaml', epochs=100)  

metrics = model.val()

print(metrics)  # print validation metrics