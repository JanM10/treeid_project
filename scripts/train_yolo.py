#!/usr/bin/env python3
"""
Script simple para entrenar YOLOv8 con la librería ultralytics.
Uso:
  python scripts/train_yolo.py --model yolov8s.pt --data data/data.yaml --epochs 30
"""
import argparse
from ultralytics import YOLO

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--model", "-m", default="yolov8s.pt", help="Modelo base (yolov8s.pt, yolov8n.pt, etc.)")
    p.add_argument("--data", "-d", default="data/data.yaml", help="Path al data.yaml")
    p.add_argument("--epochs", "-e", type=int, default=30)
    p.add_argument("--imgsz", type=int, default=640)
    p.add_argument("--batch", type=int, default=8)
    p.add_argument("--device", default="0", help="GPU id o 'cpu'")
    args = p.parse_args()

    print("Cargando modelo:", args.model)
    model = YOLO(args.model)
    print("Iniciando entrenamiento...")
    model.train(data=args.data, epochs=args.epochs, imgsz=args.imgsz, batch=args.batch, device=args.device)
    print("Entrenamiento finalizado. Revisa la carpeta runs/detect/train/")

if __name__ == "__main__":
    main()
