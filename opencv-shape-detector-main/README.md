# Geometric shape detection

Segments colored contours on near-black/white backgrounds and labels triangles, squares, rectangles, pentagons, and circles.

## Setup and execution

Use Python 3.11 and a separate virtual environment for this project. Run commands from this folder:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python check_inputs.py
python detect_shapes.py --image black_background_test.png --output annotated.png
```

On Windows, activate with `.venv\Scripts\activate`. For notebooks, select this environment’s kernel and execute from the top in a fresh kernel. The first code cell exposes `INPUT_PATHS` where old machine-specific paths existed. `PROJECT_DATA_DIR` changes the base for those configured paths; remaining relative paths use the notebook working directory.

## Inputs

No fixed external dataset is required for the default entry point. See the notes below for bundled files or command-line input requirements.

## Outputs

An annotated image, printed labels, or an interactive display.

## Implementation and limitations

Two test images are bundled. The local ShapeDetector.py is imported directly; imutils is no longer needed. Zero-area contours are skipped. All detected labels are shown together; --output allows running without a desktop GUI. White shapes on white backgrounds are not distinguishable.

## Verification

The workspace regression suite checks source/notebook validity and selected behavior with bundled or synthetic inputs. Full experiment training and historical metric reproduction are not implied. See the workspace `REFACTOR_REPORT.md` for exact test coverage and unresolved runtime requirements.

The original author states that the bundled test images came from Google Images for educational use; no redistribution license was established.
