"""Annotate geometric shapes in an image."""

import argparse
from pathlib import Path
import cv2
import numpy as np
from ShapeDetector import ShapeDetector


def annotate_shapes(image):
    if image is None or image.ndim != 3 or not image.size:
        raise ValueError("Expected a nonempty BGR image")
    result = image.copy()
    resized = cv2.resize(image, (300, max(1, int(image.shape[0] * 300 / image.shape[1]))))
    ratio = image.shape[0] / float(resized.shape[0])
    mask = cv2.inRange(resized, np.array([250] * 3), np.array([255] * 3))
    resized[mask > 0] = (0, 0, 0)
    gray = cv2.cvtColor(resized, cv2.COLOR_BGR2GRAY)
    blurred = cv2.GaussianBlur(gray, (5, 5), 0)
    threshold = cv2.threshold(blurred, 10, 255, cv2.THRESH_BINARY)[1]
    contours = cv2.findContours(threshold, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)[-2]
    detector = ShapeDetector()
    labels = []
    for contour in contours:
        moments = cv2.moments(contour)
        if moments["m00"] == 0:
            continue
        center = (
            int(moments["m10"] / moments["m00"] * ratio),
            int(moments["m01"] / moments["m00"] * ratio),
        )
        label = detector.detect(contour)
        labels.append(label)
        scaled = (contour.astype(float) * ratio).astype(np.int32)
        cv2.drawContours(result, [scaled], -1, (0, 255, 0), 2)
        cv2.putText(result, label, center, cv2.FONT_HERSHEY_SIMPLEX, 2, (5, 1, 74), 2)
    return result, labels


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("-i", "--image", required=True, type=Path)
    parser.add_argument("--output", type=Path, help="Save an image without opening a GUI")
    args = parser.parse_args()
    result, labels = annotate_shapes(cv2.imread(str(args.image)))
    print(", ".join(labels))
    if args.output:
        if not cv2.imwrite(str(args.output), result):
            raise OSError(f"Cannot write {args.output}")
    else:
        try:
            cv2.imshow("Image", result)
            cv2.waitKey(0)
        finally:
            cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
