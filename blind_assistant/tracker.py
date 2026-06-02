import logging
import numpy as np
import config

log = logging.getLogger("tracker")


def _iou(a, b):
    ax1, ay1, ax2, ay2 = a
    bx1, by1, bx2, by2 = b
    xi1 = max(ax1, bx1)
    yi1 = max(ay1, by1)
    xi2 = min(ax2, bx2)
    yi2 = min(ay2, by2)
    inter = max(0, xi2 - xi1) * max(0, yi2 - yi1)
    a_area = (ax2 - ax1) * (ay2 - ay1)
    b_area = (bx2 - bx1) * (by2 - by1)
    union = a_area + b_area - inter
    return inter / union if union > 0 else 0


def _centroid(box):
    return np.array([(box[0] + box[2]) / 2, (box[1] + box[3]) / 2])


class _Track:
    def __init__(self, det, track_id):
        self.track_id = track_id
        self.cls_name = det["class"]
        self.confidence = det["confidence"]
        self.bbox = np.array(det["bbox"], dtype=np.float32)
        self.age = 1
        self.misses = 0
        self.velocity = np.zeros(4, dtype=np.float32)
        self.max_confidence = det["confidence"]

    def predict(self):
        self.bbox = self.bbox + self.velocity

    def update(self, det):
        old_bbox = self.bbox.copy()
        new_box = np.array(det["bbox"], dtype=np.float32)
        alpha = config.TRACK_SMOOTH
        self.bbox = alpha * new_box + (1 - alpha) * self.bbox
        self.velocity = (self.bbox - old_bbox) * 0.25
        self.confidence = det["confidence"]
        self.max_confidence = max(self.max_confidence, det["confidence"])
        self.age += 1
        self.misses = 0

    def miss(self):
        self.misses += 1
        self.predict()

    @property
    def is_confirmed(self):
        return self.age >= config.TRACK_MIN_HITS

    @property
    def is_dead(self):
        return self.misses > config.TRACK_MAX_MISSES

    def to_dict(self, h, w):
        x1, y1, x2, y2 = self.bbox
        return {
            "class": self.cls_name,
            "confidence": self.max_confidence,
            "bbox": (float(x1), float(y1), float(x2), float(y2)),
            "track_id": self.track_id,
        }


class ObjectTracker:
    def __init__(self):
        self._next_id = 0
        self._tracks = []

    def reset(self):
        self._tracks.clear()
        self._next_id = 0

    def update(self, detections, frame_h, frame_w):
        if not self._tracks and not detections:
            return []
        if not self._tracks:
            for d in detections:
                self._tracks.append(_Track(d, self._next_id))
                self._next_id += 1
            return self._confirmed_tracks(frame_h, frame_w)

        for t in self._tracks:
            t.miss()

        if detections:
            matched_tracks = set()
            matched_dets = set()

            for _ in range(max(len(self._tracks), len(detections))):
                best_score = config.TRACK_IOU_MIN
                best_t = -1
                best_d = -1
                for ti, t in enumerate(self._tracks):
                    if ti in matched_tracks:
                        continue
                    for di, d in enumerate(detections):
                        if di in matched_dets:
                            continue
                        if t.cls_name != d["class"]:
                            continue
                        iou_val = _iou(t.bbox, d["bbox"])
                        score = iou_val
                        if iou_val < config.TRACK_IOU_MIN:
                            cd = np.linalg.norm(_centroid(t.bbox) - _centroid(d["bbox"]))
                            if cd < config.TRACK_CENTROID_MAX_DIST:
                                score = 0.3 * (1 - cd / config.TRACK_CENTROID_MAX_DIST)
                        if score > best_score:
                            best_score = score
                            best_t = ti
                            best_d = di
                if best_t >= 0:
                    matched_tracks.add(best_t)
                    matched_dets.add(best_d)
                    self._tracks[best_t].update(detections[best_d])
                else:
                    break

            for di, d in enumerate(detections):
                if di not in matched_dets:
                    self._tracks.append(_Track(d, self._next_id))
                    self._next_id += 1

        self._tracks = [t for t in self._tracks if not t.is_dead]
        return self._confirmed_tracks(frame_h, frame_w)

    def _confirmed_tracks(self, frame_h, frame_w):
        return [t.to_dict(frame_h, frame_w) for t in self._tracks if t.is_confirmed]
