import logging
import sys
import time
import threading
import cv2
from collections import defaultdict
import config

from detector import Detector
from ocr import OcrReader
from face_recognizer import FaceRecognizer

logging.basicConfig(level=config.LOG_LEVEL, format=config.LOG_FORMAT)
log = logging.getLogger("vision")


class VisionEngine:
    def __init__(self):
        self.detector = Detector()
        self.ocr = OcrReader()
        self.face_recognizer = FaceRecognizer()

        self._cap = None
        self._running = False
        self._thread = None
        self._last_detections = []
        self._frame_count = 0
        self._face_counter = 0
        self._latest_frame = None
        self._frame_lock = threading.Lock()
        self._detection_lock = threading.Lock()

    def _validate_camera(self):
        cap = cv2.VideoCapture(config.CAMERA_SOURCE)
        cap.set(cv2.CAP_PROP_FRAME_WIDTH, config.CAMERA_WIDTH)
        cap.set(cv2.CAP_PROP_FRAME_HEIGHT, config.CAMERA_HEIGHT)
        if not cap.isOpened():
            log.error("Camera not available at source %d", config.CAMERA_SOURCE)
            return None
        ret, frame = cap.read()
        if not ret or frame is None:
            log.error("Camera opened but no frames received")
            cap.release()
            return None
        log.info("Camera validated (source %d)", config.CAMERA_SOURCE)
        return cap

    def _validate_model(self):
        import os
        if not os.path.isfile(config.YOLO_MODEL_PATH):
            log.warning("YOLO model not found at %s", config.YOLO_MODEL_PATH)

    @property
    def ready(self):
        return self._running and self._cap is not None

    @property
    def last_detections(self):
        with self._detection_lock:
            return list(self._last_detections)

    @property
    def latest_frame(self):
        with self._frame_lock:
            return self._latest_frame.copy() if self._latest_frame is not None else None

    def start(self):
        log.info("Starting Vision Engine ...")
        self._validate_model()

        self.detector.start()
        self.ocr.start()
        self.face_recognizer.start()

        self._cap = self._validate_camera()
        if self._cap is None:
            log.error("Camera not available. Please check your webcam.")
            return False

        self._running = True
        self._thread = threading.Thread(target=self._camera_loop, daemon=True)
        self._thread.start()
        log.info("Vision engine ready — processing in background")
        return True

    def stop(self):
        self._running = False
        if self._thread:
            self._thread.join(timeout=3)
        if self._cap:
            self._cap.release()
        self.detector.stop()
        self.ocr.stop()
        self.face_recognizer.stop()
        cv2.destroyAllWindows()
        log.info("Vision engine stopped")

    def _camera_loop(self):
        while self._running:
            ret, frame = self._cap.read()
            if not ret:
                log.warning("Lost camera feed — reconnecting ...")
                time.sleep(0.5)
                continue

            self._frame_count += 1

            with self._frame_lock:
                self._latest_frame = frame.copy()

            try:
                detections = self.detector.detect(frame)
                if detections is not None:
                    with self._detection_lock:
                        self._last_detections = detections
                    if self._frame_count % 100 == 0:
                        log.info("Frame %d: %d objects detected", self._frame_count, len(self._last_detections))
            except Exception as e:
                log.error("Detection error: %s", e)

            if self.face_recognizer.ready:
                self._face_counter += 1
                if self._face_counter >= config.FACE_DETECTION_INTERVAL:
                    self._face_counter = 0
                    try:
                        self.face_recognizer.update(frame)
                    except Exception as e:
                        log.error("Face recognition error: %s", e)

    def describe_scene(self):
        with self._detection_lock:
            detections = list(self._last_detections)

        if not detections:
            return "I see nothing in particular."

        left = []
        center = []
        right = []
        for d in detections:
            pos = d.get("position", "center")
            dist = d.get("distance", "medium")
            cls_name = d["class"]
            conf = d.get("confidence", 0)
            label = cls_name if conf > 0.3 else f"maybe a {cls_name}"
            entry = f"{label} {dist}" if dist else label
            if pos == "left":
                left.append(entry)
            elif pos == "right":
                right.append(entry)
            else:
                center.append(entry)

        parts = []
        if left:
            parts.append("On your left: " + ", ".join(left))
        if center:
            parts.append("In front: " + ", ".join(center))
        if right:
            parts.append("On your right: " + ", ".join(right))

        if self.face_recognizer.ready:
            names = list(set(f["name"] for f in self.face_recognizer.current_faces if f["name"] != "unknown"))
            if names:
                parts.append("I see " + ", ".join(names))

        return ". ".join(parts) + "."

    def read_text(self):
        frame = self.latest_frame
        if frame is None:
            return "Camera not available."

        if not self.ocr.ready:
            return "OCR not available."

        log.info("Triggering OCR ...")
        text = self.ocr.read_text(frame)
        if text:
            log.info("OCR: %s", text[:200])
            return text
        else:
            return "No text found."

    def show_preview(self):
        cv2.namedWindow("Vision Engine", cv2.WINDOW_NORMAL)
        while self._running:
            frame = self.latest_frame
            if frame is None:
                time.sleep(0.1)
                continue

            display = frame.copy()
            detections = self.last_detections
            for d in detections:
                x1, y1, x2, y2 = map(int, d["bbox"])
                cv2.rectangle(display, (x1, y1), (x2, y2), (0, 255, 0), 2)
                cv2.putText(display, f"{d['class']} {d.get('position', '')} {d.get('distance', '')}",
                            (x1, y1 - 8), cv2.FONT_HERSHEY_SIMPLEX, 0.45, (0, 255, 0), 1)

            if self.face_recognizer.ready:
                for f in self.face_recognizer.current_faces:
                    x1, y1, x2, y2 = map(int, f["bbox"])
                    cv2.rectangle(display, (x1, y1), (x2, y2), (255, 0, 0), 2)
                    cv2.putText(display, f["name"], (x1, y1 - 8),
                                cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 0, 0), 1)

            cv2.putText(display, "Q: quit | R: read text | D: describe",
                        (10, display.shape[0] - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.45, (200, 200, 200), 1)
            cv2.imshow("Vision Engine", display)

            key = cv2.waitKey(1) & 0xFF
            if key == ord("q"):
                break
            elif key == ord("r"):
                text = self.read_text()
                print(f"[OCR] {text}")
            elif key == ord("d"):
                desc = self.describe_scene()
                print(f"[Scene] {desc}")

        self.stop()


if __name__ == "__main__":
    engine = VisionEngine()
    if engine.start():
        try:
            engine.show_preview()
        except KeyboardInterrupt:
            pass
        finally:
            engine.stop()
