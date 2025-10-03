# from ultralytics import YOLO

# model = YOLO("yolov8s.pt")  # modelo small preentrenado
# results = model("imagen_prueba.jpg")
# results[0].show()

# from ultralytics import YOLO
# model = YOLO("yolov8s.pt")   # base preentrenada (small)
# model.train(data="data.yaml", epochs=30, imgsz=640, batch=16, device=0)

from ultralytics import YOLO

# carga el mejor modelo entrenado
model = YOLO("runs/detect/train/weights/best.pt")

# results = model("data/images/test/bp_262118_4_174541_4_19_jpg.rf.83019ff6f2b13a182d37ac45375e012f.jpeg")  # una imagen de prueba
# results[0].show()   # muestra la imagen con cajas dibujadas

results = model("data/images/test", save=True)

