# Concentration Tracker

I built this Python webcam app to estimate focus from eye measurements and detect phones in the camera feed. It displays a focus score from 0 to 10 and raises an alert when the score is below 6 or YOLO detects a phone.

## What the app displays

The app processes frames from webcam device `0`. When it detects a face, it displays:

- A focus score from `0` to `10`.
- A blink ratio calculated from eye landmarks.
- A gaze direction: `LEFT`, `RIGHT` or `CENTER`.
- A `Not Focused!` warning when the score is below `6`.
- An FPS counter.

The app also displays:

- Bounding boxes and confidence scores for detected objects.
- A phone alert when YOLO classifies an object as `cell phone`.

Press `Esc` to close the webcam window.

## Focus score

The score combines the blink ratio and gaze direction. It does not use head pose.

| Input | Score |
| --- | ---: |
| Blink ratio below `0.20` | 0 |
| Blink ratio from `0.20` to `0.30`, inclusive | 5 |
| Blink ratio above `0.30` | 10 |
| Gaze is `CENTER` | 10 |
| Any other gaze direction | 0 |

The app averages the blink and gaze scores and converts the result to an integer. It displays `Not Focused!` when the result is below `6`.

This score is a simple heuristic. It is not a validated measure of attention or concentration.

## Phone detection

The app uses Ultralytics YOLOv8 with the `yolov8n.pt` model. It runs augmented inference with a confidence threshold of `0.50`. The threshold applies to all detected classes, not only phones.

The app draws boxes for all objects that pass the threshold. It displays `ALERT: PHONE DETECTED!` when any box has the `cell phone` class.

The model can miss phones, especially when they appear small or at unusual angles. A lower threshold and augmented inference can improve recall, but can also increase false positives and reduce the frame rate. The app does not use a custom-trained phone model.

## Requirements

- Python 3
- A webcam
- The packages listed in [requirements.txt](requirements.txt)

The app loads `yolov8n.pt` from the working directory. Ultralytics may download the model weights the first time the app runs if the file is not present.

## Setup and run

Run these commands from the `concentration_tracker` directory in Windows PowerShell:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python main.py
```

Allow webcam access when prompted. The app opens the webcam feed in a window.

## Project files

| File | Purpose |
| --- | --- |
| `main.py` | Reads webcam frames, runs face and object detection, and displays the results. |
| `tracking.py` | Calculates the blink ratio and estimates horizontal gaze direction from MediaPipe Face Mesh landmarks. |
| `scoring.py` | Combines blink and gaze scores and determines when to show the focus warning. |
| `ui.py` | Draws the score, blink ratio, gaze direction, warning and FPS on the frame. |
| `requirements.txt` | Lists the Python packages used by the app. |
