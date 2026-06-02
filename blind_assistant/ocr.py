import logging
import easyocr
import config

log = logging.getLogger("ocr")


class OcrReader:
    def __init__(self):
        self._reader = None
        self._ready = False

    @property
    def ready(self):
        return self._ready

    def start(self):
        try:
            log.info("Initializing EasyOCR ...")
            self._reader = easyocr.Reader([config.OCR_LANG], gpu=False)
            self._ready = True
            log.info("OCR ready")
        except Exception as e:
            log.error("Failed to initialize OCR: %s", e)
            self._ready = False

    def stop(self):
        self._reader = None
        self._ready = False
        log.info("OCR stopped")

    def read_text(self, frame):
        if not self._ready or self._reader is None:
            return ""
        try:
            results = self._reader.readtext(frame)
            lines = []
            for bbox, text, confidence in results:
                if confidence < config.OCR_CONFIDENCE_THRESHOLD:
                    continue
                cleaned = text.strip()
                if len(cleaned) < config.OCR_MIN_TEXT_LENGTH:
                    continue
                lines.append(cleaned)
            return ". ".join(lines) if lines else ""
        except Exception as e:
            log.error("OCR read error: %s", e)
            return ""
