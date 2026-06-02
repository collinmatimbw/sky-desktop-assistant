import logging
import os

# ── Paths ──────────────────────────────────────────────────────────
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
YOLO_MODEL_PATH = os.path.join(BASE_DIR, "yolo11x.pt")
KNOWN_FACES_DIR = os.path.join(BASE_DIR, "known_faces")

WHISPER_MODEL_SIZE = "tiny"
OCR_LANG = "en"

# ── Camera ──────────────────────────────────────────────────────────
CAMERA_SOURCE = 0
CAMERA_WIDTH = 640
CAMERA_HEIGHT = 480
FRAME_SKIP = 1

# ── Detection ────────────────────────────────────────────────────────
CONFIDENCE_THRESHOLD = 0.10
IOU_THRESHOLD = 0.45
INFERENCE_SIZE = (1280, 1280)

# ── Temporal filtering ───────────────────────────────────────────────
# Object must be seen in at least this many frames before reporting
TRACK_MIN_HITS = 1
# Object can disappear for this many frames before being removed
TRACK_MAX_MISSES = 3
# Smoothing factor (0.0 = raw, 1.0 = no update)
TRACK_SMOOTH = 0.5
# IoU threshold for matching
TRACK_IOU_MIN = 0.25
# Centroid distance threshold (pixels) for matching when IoU is low
TRACK_CENTROID_MAX_DIST = 150

# ── Spatial zones ────────────────────────────────────────────────
LEFT_ZONE = 0.25
RIGHT_ZONE = 0.75
NEAR_THRESHOLD = 0.08
CLOSE_THRESHOLD = 0.20

# ── OCR ──────────────────────────────────────────────────────────────
OCR_MIN_TEXT_LENGTH = 3
OCR_CONFIDENCE_THRESHOLD = 0.40

# ── Whisper ──────────────────────────────────────────────────────────
WHISPER_ENERGY_THRESHOLD = 30
WHISPER_RECORD_TIMEOUT = 3.0
WHISPER_PHRASE_TIMEOUT = 1.5
MIC_DEVICE = None

# ── Snap Detection ───────────────────────────────────────────────────
SNAP_RMS_THRESHOLD = 0.20
SNAP_MIN_DURATION = 0.02
SNAP_MAX_DURATION = 0.15
SNAP_COOLDOWN = 1.0

# ── Face Recognition ─────────────────────────────────────────────────
FACE_RECOGNITION_INTERVAL = 1.0
FACE_MATCH_TOLERANCE = 0.6
FACE_DETECTION_INTERVAL = 5

# ── TTS ──────────────────────────────────────────────────────────────
TTS_VOICE = "en-US-ChristopherNeural"

# ── Emergency ────────────────────────────────────────────────────────
EMERGENCY_ALARM_VOLUME = 0.8
EMERGENCY_ALARM_REPEAT = 3
EMERGENCY_LOG_EVENT = True

# ── Logging ───────────────────────────────────────────────────────────
LOG_LEVEL = logging.INFO
LOG_FORMAT = "%(asctime)s [%(levelname)s] %(name)s: %(message)s"
