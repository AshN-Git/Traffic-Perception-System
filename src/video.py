"""Video input utilities for the traffic perception project."""

import cv2


class VideoSource:
    """Read frames and basic information from a video source."""

    def __init__(self, source):
        self.cap = cv2.VideoCapture(source)

        if not self.cap.isOpened():
            self.cap.release()
            raise RuntimeError(f"Could not open video source: {source}")

        self.fps = self.cap.get(cv2.CAP_PROP_FPS)
        self.width = int(self.cap.get(cv2.CAP_PROP_FRAME_WIDTH))
        self.height = int(self.cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
        self.frame_count = int(self.cap.get(cv2.CAP_PROP_FRAME_COUNT))

    def read(self):
        return self.cap.read()

    def release(self):
        if self.cap.isOpened():
            self.cap.release()

    def is_opened(self):
        return self.cap.isOpened()

