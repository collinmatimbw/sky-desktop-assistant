import logging
import cv2
import numpy as np
from ultralytics import YOLO
import config
from tracker import ObjectTracker

log = logging.getLogger("detector")


def classify_position(x1, x2, frame_w):
    cx = (x1 + x2) / 2.0 / max(frame_w, 1)
    if cx < config.LEFT_ZONE:
        return "left"
    if cx > config.RIGHT_ZONE:
        return "right"
    return "center"


def classify_distance(y1, y2, frame_h):
    ratio = (y2 - y1) / max(frame_h, 1)
    if ratio > config.CLOSE_THRESHOLD:
        return "near" if ratio > config.CLOSE_THRESHOLD * 1.5 else "medium"
    if ratio > config.NEAR_THRESHOLD:
        return "medium"
    return "far"


class Detector:
    def __init__(self):
        self._model = None
        self._tracker = ObjectTracker()
        self._frame_count = 0
        self._ready = False

    @property
    def ready(self):
        return self._ready

    def start(self):
        try:
            log.info("Loading model from %s ...", config.YOLO_MODEL_PATH)
            self._model = YOLO(config.YOLO_MODEL_PATH)
            self._ready = True
            log.info("Detector ready (YOLO11s)")
        except Exception as e:
            log.error("Failed to load model: %s", e)
            self._ready = False

    def stop(self):
        self._model = None
        self._tracker.reset()
        self._ready = False
        log.info("Detector stopped")

    def detect(self, frame):
        if not self._ready or self._model is None:
            return []

        self._frame_count += 1
        h, w = frame.shape[:2]

        if config.FRAME_SKIP > 0 and self._frame_count % (config.FRAME_SKIP + 1) != 0:
            tracked = self._tracker.update([], h, w)
            return self._annotate_positions(tracked, w, h)

        try:
            rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            results = self._model(
                rgb,
                imgsz=config.INFERENCE_SIZE,
                conf=config.CONFIDENCE_THRESHOLD,
                iou=config.IOU_THRESHOLD,
                verbose=False,
            )[0]

            raw = []
            if results.boxes is not None:
                for box, cls_id, conf in zip(
                    results.boxes.xyxy, results.boxes.cls, results.boxes.conf
                ):
                    cls_name = results.names[int(cls_id)]
                    x1, y1, x2, y2 = map(float, box)
                    raw.append({
                        "class": cls_name,
                        "confidence": float(conf),
                        "bbox": (x1, y1, x2, y2),
                    })

            tracked = self._tracker.update(raw, h, w)
            return self._annotate_positions(tracked, w, h)

        except Exception as e:
            log.error("Detection error: %s", e)
            return []

    @staticmethod
    def _annotate_positions(tracked, w, h):
        for det in tracked:
            x1, y1, x2, y2 = det["bbox"]
            det["position"] = classify_position(x1, x2, w)
            det["distance"] = classify_distance(y1, y2, h)
        return tracked
