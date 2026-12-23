"""Frame preprocessing utilities."""

import cv2


def resize_frame(frame, target_width):
    """Resize a frame to the given width without changing its aspect ratio."""
    if frame is None:
        raise ValueError("frame cannot be None")
    if target_width <= 0:
        raise ValueError("target_width must be positive")

    height, width = frame.shape[:2]

    scale = target_width / width
    new_height = int(height * scale)

    return cv2.resize(frame, (target_width, new_height))


def crop_roi(frame, x1, y1, x2, y2):
    """Crop and return a rectangular region from the frame."""
    if frame is None:
        raise ValueError("frame cannot be None")

    height, width = frame.shape[:2]
    if not (0 <= x1 < x2 <= width and 0 <= y1 < y2 <= height):
        raise ValueError("ROI coordinates must be inside the frame and x2/y2 must exceed x1/y1")

    return frame[y1:y2, x1:x2]


def to_grayscale(frame):
    """Convert a BGR frame into a grayscale image."""
    if frame is None:
        raise ValueError("frame cannot be None")

    return cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)


def gaussian_blur(frame, kernel_size=(9, 9), sigma=0):
    """Apply Gaussian blur using the selected kernel size."""
    if frame is None:
        raise ValueError("frame cannot be None")

    # Gaussian kernel dimensions need to be positive odd numbers
    kernel_width, kernel_height = kernel_size
    if (kernel_width <= 0 or kernel_height <= 0 or
            kernel_width % 2 == 0 or kernel_height % 2 == 0):
        raise ValueError("kernel dimensions must be positive odd numbers")

    return cv2.GaussianBlur(frame, kernel_size, sigma)
