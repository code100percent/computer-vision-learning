from ultralytics import YOLO

model = YOLO("yolo26n.pt")

results = model("D:/dev/ai_lessons_opencv/demoImages/unknown/u12.jpg",show=True,save=True) 