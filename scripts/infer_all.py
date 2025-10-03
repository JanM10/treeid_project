#!/usr/bin/env python3
"""
Inferir sobre una carpeta (test) y guardar resultados.
Uso:
  python scripts/infer_all.py --weights runs/detect/train/weights/best.pt --source data/images/test --save --outdir runs/detect/predict
"""
import argparse
from ultralytics import YOLO
import os

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--weights", "-w", default="runs/detect/train/weights/best.pt")
    p.add_argument("--source", "-s", default="data/images/test")
    p.add_argument("--save", action="store_true", help="Guardar imágenes con predicciones")
    p.add_argument("--outdir", default="runs/detect/predict")
    args = p.parse_args()

    os.makedirs(args.outdir, exist_ok=True)
    model = YOLO(args.weights)
    print(f"Ejecutando inferencia en: {args.source}")
    res = model(args.source, save=args.save, save_dir=args.outdir)
    print("Inferencia completada. Revisa:", args.outdir)

if __name__ == "__main__":
    main()
