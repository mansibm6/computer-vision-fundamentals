# Interactive color detection

Finds the closest named RGB color by Manhattan distance when an image is double-clicked.

## Setup and execution

Use Python 3.11 and a separate virtual environment for this project. Run commands from this folder:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python check_inputs.py
python detect_color.py --image color_detector_test.jpg
```

On Windows, activate with `.venv\Scripts\activate`. For notebooks, select this environment’s kernel and execute from the top in a fresh kernel. The first code cell exposes `INPUT_PATHS` where old machine-specific paths existed. `PROJECT_DATA_DIR` changes the base for those configured paths; remaining relative paths use the notebook working directory.

## Inputs

No fixed external dataset is required for the default entry point. See the notes below for bundled files or command-line input requirements.

## Outputs

An interactive image window showing the color name and RGB values.

## Implementation and limitations

colors.csv and color_detector_test.jpg are bundled. Requires a desktop GUI; use opencv-python rather than its headless package. Last matching palette row wins equal-distance ties, preserving the original behavior. Sampling now uses the original image rather than pixels from the annotation overlay.

## Verification

The workspace regression suite checks source/notebook validity and selected behavior with bundled or synthetic inputs. Full experiment training and historical metric reproduction are not implied. See the workspace `REFACTOR_REPORT.md` for exact test coverage and unresolved runtime requirements.

## Original references

These links were retained from the original project notes; availability and licensing must be checked by the person obtaining the data.

- https://github.com/codebrainz/color-names/blob/master/output/colors.csv
- https://data-flair.training/blogs/project-in-python-colour-detection/
