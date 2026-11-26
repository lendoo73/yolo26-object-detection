# YOLO26 Object Detection

Run Ultralytics YOLO26 object detection on an image, video, or webcam using OpenCV.

This project contains the inference script and sample media from the YOLO Masterclass. Model weights are not included; the official `yolo26n.onnx` file is intentionally kept local.

## Requirements

- Python
- A compatible YOLO26 ONNX model, supplied separately

Install the Python dependencies:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

## Usage

Place a compatible model at `yolo26n.onnx`, or pass its path with `--model`:

```powershell
python detection.py --source data\images\zidane.jpg --model path\to\yolo26n.onnx
python detection.py --source data\videos\road.mp4 --model path\to\yolo26n.onnx
python detection.py --source 0 --model path\to\yolo26n.onnx
```

Press `q` in the display window to exit. Use `--thickness` to change the bounding-box line width.

See the [Ultralytics YOLO26 documentation](https://docs.ultralytics.com/models/yolo26/) for model information and ONNX export guidance.

## Project source

Part of the [YOLO Masterclass](https://www.udemy.com/course/yolo-masterclass-deep-learning-computer-vision-course/).
