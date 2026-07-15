"""Camera-to-workspace transform and optional YOLO inference adapter.

The module is runnable without ROS. Install ultralytics/opencv-python to use
image inference. Coordinates are millimetres in the calibrated work plane.
"""
from dataclasses import dataclass
from typing import Iterable
import json
import numpy as np


@dataclass(frozen=True)
class PickTarget:
    label: str
    confidence: float
    pixel_xy: tuple[float,float]
    workspace_xy_mm: tuple[float,float]
    yaw_deg: float


def apply_homography(pixel_xy: tuple[float,float], h: np.ndarray) -> tuple[float,float]:
    p=np.array([pixel_xy[0],pixel_xy[1],1.0],dtype=float)
    q=h@p
    if abs(q[2]) < 1e-12: raise ValueError("invalid homography result")
    return float(q[0]/q[2]),float(q[1]/q[2])


def load_calibration(path: str) -> np.ndarray:
    with open(path,"r",encoding="utf-8") as f: data=json.load(f)
    h=np.asarray(data["pixel_to_workspace_homography"],dtype=float)
    if h.shape != (3,3): raise ValueError("homography must be 3x3")
    return h


def detections_to_targets(detections: Iterable[dict], h: np.ndarray) -> list[PickTarget]:
    targets=[]
    for d in detections:
        cx=(float(d["x1"])+float(d["x2"]))/2; cy=(float(d["y1"])+float(d["y2"]))/2
        targets.append(PickTarget(str(d["label"]),float(d["confidence"]),(cx,cy),apply_homography((cx,cy),h),float(d.get("yaw_deg",0.0))))
    return sorted(targets,key=lambda t:t.confidence,reverse=True)


def run_yolo(image_path: str, weights: str, confidence: float=0.5) -> list[dict]:
    from ultralytics import YOLO
    model=YOLO(weights); result=model(image_path,conf=confidence,verbose=False)[0]
    names=result.names; rows=[]
    for b in result.boxes:
        x1,y1,x2,y2=map(float,b.xyxy[0].tolist()); cls=int(b.cls[0]); conf=float(b.conf[0])
        rows.append({"label":names[cls],"confidence":conf,"x1":x1,"y1":y1,"x2":x2,"y2":y2})
    return rows


if __name__ == "__main__":
    h=load_calibration("sample_calibration.json")
    sample=[{"label":"hex_nut","confidence":0.96,"x1":300,"y1":200,"x2":360,"y2":260,"yaw_deg":30}]
    print(detections_to_targets(sample,h)[0])
