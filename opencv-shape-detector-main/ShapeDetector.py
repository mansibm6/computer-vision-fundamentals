"""Classify polygon contours using the original perimeter approximation."""

import cv2


class ShapeDetector:
    def detect(self, contour):
        if contour is None or len(contour) < 3:
            return "unidentified"
        perimeter = cv2.arcLength(contour, True)
        approx = cv2.approxPolyDP(contour, 0.04 * perimeter, True)
        vertices = len(approx)
        if vertices == 3:
            return "triangle"
        if vertices == 4:
            _, _, width, height = cv2.boundingRect(approx)
            if not height:
                return "unidentified"
            return "square" if 0.95 <= width / height <= 1.05 else "rectangle"
        if vertices == 5:
            return "pentagon"
        return "circle"
