# Parking Spot Detection System

<div align="center">

[![Language: English](https://img.shields.io/badge/Language-English-blue?style=for-the-badge&logo=translate)](README.md)
[![Język: Polski](https://img.shields.io/badge/Język-Polski-red?style=for-the-badge&logo=translate)](README.pl.md)

![Python](https://img.shields.io/badge/Python-3.8%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![YOLOv8](https://img.shields.io/badge/YOLOv8-Ultralytics-00FFFF?style=for-the-badge&logo=yolo&logoColor=black)
![OpenCV](https://img.shields.io/badge/OpenCV-Computer_Vision-5C3EE8?style=for-the-badge&logo=opencv&logoColor=white)
![Tkinter](https://img.shields.io/badge/GUI-Tkinter-FF6F00?style=for-the-badge)
![Web Dashboard](https://img.shields.io/badge/Frontend-HTML5_--_JS-E34F26?style=for-the-badge&logo=html5&logoColor=white)
![License](https://img.shields.io/badge/License-GPL_v3-green?style=for-the-badge)

</div>

---

**Parking Spot Detection System** is an end-to-end computer vision and real-time monitoring platform designed to automate parking space availability tracking. The project integrates custom ROI slot annotation, fine-tuned YOLOv8 deep learning models, multi-frame temporal smoothing, and a dynamic web dashboard.

This project was developed to provide an accessible, high-precision solution for smart parking management across static images, video files, and live YouTube streams.

## Core Features

- **Interactive Slot Annotator**: Built-in Tkinter GUI for drawing and adjusting custom parking slot boundaries, supporting both regular and handicapped parking spots.
- **Multi-Source Detection**: Real-time processing for static images, local video recordings, and live video streams directly from YouTube URLs.
- **YOLOv8 Vehicle Localization**: Utilizes custom fine-tuned weights (`models/model_rap4.pt`) to detect vehicles with high confidence.
- **Temporal Smoothing Buffer**: Multi-frame evaluation ($N$-frame history) that eliminates flickering state transitions and false positives caused by temporary occlusions.
- **Real-Time Visual Overlay**: Generates output frames with color-coded bounding boxes (Green = Free spot, Red = Occupied spot).
- **Web Dashboard Integration**: Lightweight web interface that synchronizes parking slot availability via dynamic JSON state updates (`is_free.json`).

## System Architecture

The platform consists of three primary components:

1. **Slot Selection GUI (`crop.py`)**: An interactive Tkinter annotation tool where users define parking space bounding boxes saved directly into `coords.txt`.
2. **Inference & Processing Engine (`main.py` & `analyzing_parking_slots_main.py`)**: Responsible for frame ingestion, image normalization, YOLOv8 object detection, IoU slot occupancy math, and temporal buffer evaluation.
3. **Web Frontend (`strona_internetowa/`)**: A responsive web interface that dynamically fetches `is_free.json` to present live parking occupancy statistics.

## Tech Stack

- **Computer Vision & AI**: Python 3.8+, YOLOv8 (Ultralytics), OpenCV, NumPy
- **GUI & Annotation**: Tkinter, PIL (Pillow)
- **Stream Processing**: yt-dlp, OpenCV VideoCapture
- **Frontend & Web**: HTML5, CSS3, JavaScript (Fetch API, JSON)
- **Model Weights**: PyTorch (`.pt`)

## Getting Started

### Prerequisites

- [Python 3.8+](https://www.python.org/downloads/)
- [Git](https://git-scm.com/)
- Tkinter library installed on your system (e.g., `sudo apt install python3-tk` on Debian/Ubuntu)

### Quick Start

1. **Clone the repository**:

   ```bash
   git clone https://github.com/Matuker/parking_detection.git
   cd parking_detection
   ```

2. **Create and activate a virtual environment** *(optional but recommended)*:

   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Linux/macOS
   # venv\Scripts\activate   # On Windows
   ```

3. **Install dependencies**:

   ```bash
   pip install ultralytics opencv-python pillow yt-dlp numpy
   ```

4. **Define Parking Slots (Selection Mode)**:
   Run the interactive selection tool to define parking slot coordinates:

   ```bash
   python3 main.py selection source-photos/parking.jpg
   ```

   - **Left-click + Drag**: Draw a parking slot.
   - **Arrow Keys**: Adjust bounding box position.
   - **Spacebar**: Save current slot.
   - **`n`**: Toggle regular ↔ handicapped spot tag.
   - **`s`**: Export all coordinates to `tmp_files/coords.txt`.
   - **`q`**: Quit GUI.

5. **Run Real-Time Detection**:

   ```bash
   python3 main.py detection source-photos/parking.jpg
   ```

6. **View Web Dashboard**:
   Open [`strona_internetowa/kod_strony/main.html`](file:///mnt/GAMMIX/Code%20Projekty/parking_detection/strona_internetowa/kod_strony/main.html) in your browser to inspect live parking occupancy updates.

## Authors

- [Matuker](https://github.com/Matuker)
- [xxxDKGxxx](https://github.com/xxxDKGxxx)
- [sreberek](https://github.com/sreberek)

## License

This project is licensed under the GPL v3 License.
