import logging
import os
import cv2
import numpy as np
import config

log = logging.getLogger("face_recognizer")

try:
    import face_recognition as fr
    HAS_FACE_REC = True
except ImportError:
    HAS_FACE_REC = False
    log.warning("face_recognition not installed — face recognition disabled")


class FaceRecognizer:
    def __init__(self):
        self._known_encodings = []
        self._known_names = []
        self._current_faces = []
        self._ready = False
        self._running = False

    @property
    def ready(self):
        return self._ready and HAS_FACE_REC

    @property
    def current_faces(self):
        return list(self._current_faces)

    def start(self):
        if not HAS_FACE_REC:
            log.warning("Face recognition disabled")
            return
        try:
            self._load_known_faces()
            self._running = True
            self._ready = True
            log.info("Face recognizer ready (%d known people)", len(self._known_names))
        except Exception as e:
            log.error("Face recognizer init failed: %s", e)
            self._ready = False

    def stop(self):
        self._running = False
        self._current_faces.clear()
        log.info("Face recognizer stopped")

    def update(self, frame):
        if not self.ready or frame is None:
            return
        try:
            small = cv2.resize(frame, (0, 0), fx=0.5, fy=0.5)
            rgb = cv2.cvtColor(small, cv2.COLOR_BGR2RGB)
            boxes = fr.face_locations(rgb, model="hog")
            if not boxes:
                self._current_faces = []
                return
            encodings = fr.face_encodings(rgb, boxes)
            results = []
            for box, enc in zip(boxes, encodings):
                name = self._match_face(enc)
                top, right, bottom, left = box
                results.append({
                    "name": name,
                    "bbox": (left * 2, top * 2, right * 2, bottom * 2),
                })
            self._current_faces = results
        except Exception as e:
            log.debug("Face recognition error: %s", e)

    def _load_known_faces(self):
        self._known_encodings.clear()
        self._known_names.clear()
        if not os.path.isdir(config.KNOWN_FACES_DIR):
            log.info("No known_faces directory at %s", config.KNOWN_FACES_DIR)
            return
        for entry in os.listdir(config.KNOWN_FACES_DIR):
            entry_path = os.path.join(config.KNOWN_FACES_DIR, entry)
            if os.path.isdir(entry_path):
                person_name = entry
                for fname in os.listdir(entry_path):
                    if fname.lower().endswith((".jpg", ".jpeg", ".png")):
                        self._load_face(os.path.join(entry_path, fname), person_name)
            elif entry.lower().endswith((".jpg", ".jpeg", ".png")):
                self._load_face(entry_path, os.path.splitext(entry)[0])

    def _load_face(self, path, person_name):
        try:
            image = fr.load_image_file(path)
            encodings = fr.face_encodings(image)
            if encodings:
                self._known_encodings.append(encodings[0])
                self._known_names.append(person_name)
                log.debug("Loaded face: %s", person_name)
        except Exception as e:
            log.error("Error loading %s: %s", path, e)

    def _match_face(self, encoding):
        if not self._known_encodings:
            return "unknown"
        matches = fr.compare_faces(
            self._known_encodings, encoding, tolerance=config.FACE_MATCH_TOLERANCE
        )
        if True not in matches:
            return "unknown"
        distances = fr.face_distance(self._known_encodings, encoding)
        best = int(np.argmin(distances))
        return self._known_names[best] if matches[best] else "unknown"
