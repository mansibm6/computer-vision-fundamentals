"""Interactive nearest-color lookup; double-click an image and press Escape to quit."""

import argparse
from pathlib import Path
import cv2
import numpy as np
import pandas as pd

COLUMNS = ["color", "color_name", "hex", "R", "G", "B"]


def load_palette(path):
    palette = pd.read_csv(path, names=COLUMNS, header=None)
    rgb = palette[["R", "G", "B"]].apply(pd.to_numeric, errors="raise")
    if palette.empty or palette.isna().any().any() or not rgb.isin(range(256)).all().all():
        raise ValueError("Palette requires names and RGB integers in [0, 255]")
    return palette


def get_color_name(red, green, blue, palette):
    """Use Manhattan distance, preserving the original last-match tie rule."""
    values = palette[["R", "G", "B"]].to_numpy(dtype=np.int64)
    distances = np.abs(values - np.array([red, green, blue], dtype=np.int64)).sum(axis=1)
    if not len(distances):
        raise ValueError("Palette is empty")
    index = len(distances) - 1 - distances[::-1].argmin()
    return str(palette.iloc[index]["color_name"])


def run(image_path, palette_path):
    original = cv2.imread(str(image_path))
    if original is None:
        raise ValueError(f"Cannot read image: {image_path}")
    palette = load_palette(palette_path)
    display = original.copy()

    def on_click(event, x, y, flags, param):
        if event != cv2.EVENT_LBUTTONDBLCLK or not (
            0 <= y < original.shape[0] and 0 <= x < original.shape[1]
        ):
            return
        blue, green, red = map(int, original[y, x])
        display[:] = original
        label = f"{get_color_name(red, green, blue, palette)} R={red} G={green} B={blue}"
        cv2.rectangle(display, (20, 20), (750, 60), (blue, green, red), -1)
        color = (0, 0, 0) if red + green + blue >= 600 else (255, 255, 255)
        cv2.putText(display, label, (50, 50), 2, 0.8, color, 2, cv2.LINE_AA)

    try:
        cv2.namedWindow("image")
        cv2.setMouseCallback("image", on_click)
        while True:
            cv2.imshow("image", display)
            if (
                cv2.waitKey(20) & 0xFF == 27
                or cv2.getWindowProperty("image", cv2.WND_PROP_VISIBLE) < 1
            ):
                break
    finally:
        cv2.destroyAllWindows()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("-i", "--image", required=True, type=Path)
    parser.add_argument("--palette", type=Path, default=Path(__file__).with_name("colors.csv"))
    args = parser.parse_args()
    run(args.image, args.palette)


if __name__ == "__main__":
    main()
