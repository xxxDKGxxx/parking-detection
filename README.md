# 🅿️ Parking Spot Detection & Real-Time Monitoring System

<div align="center">

[![Language: English](https://img.shields.io/badge/Language-English-blue?style=for-the-badge&logo=translate)](README.md)
[![Język: Polski](https://img.shields.io/badge/Język-Polski-red?style=for-the-badge&logo=translate)](README.pl.md)

![Python](https://img.shields.io/badge/Python-3.8%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![YOLOv8](https://img.shields.io/badge/YOLOv8-Ultralytics-00FFFF?style=for-the-badge&logo=yolo&logoColor=black)
![OpenCV](https://img.shields.io/badge/OpenCV-Computer_Vision-5C3EE8?style=for-the-badge&logo=opencv&logoColor=white)
![Tkinter](https://img.shields.io/badge/GUI-Tkinter-FF6F00?style=for-the-badge)
![Web Dashboard](https://img.shields.io/badge/Frontend-HTML5_--_JS-E34F26?style=for-the-badge&logo=html5&logoColor=white)
![License](https://img.shields.io/badge/License-GPL_v3-green?style=for-the-badge)

<p align="center">
  <b>An end-to-end computer vision solution for real-time parking space availability tracking using fine-tuned YOLOv8 models, custom slot coordinate annotation, temporal filtering, and a live web dashboard.</b>
</p>

</div>

---

## 🚀 Features

* **Interactive Slot Annotator (GUI):** Built-in Tkinter interface to draw, adjust, and tag custom parking slot bounding boxes (supports regular and handicapped parking spots).
* **Real-Time Video & Stream Detection:** Process static images, offline video files, or live streams directly from YouTube links.
* **YOLOv8 Vehicle Detection:** Leverages deep learning (`models/model_rap4.pt`) optimized for high-precision vehicle localization.
* **Temporal Smoothing Buffer:** Multi-frame evaluation ($N$-frame history) eliminates flickering state transitions and false positives caused by temporary occlusion.
* **Live Visual Overlay:** Renders color-coded bounding boxes on output frames (🟢 Green = Free spot, 🔴 Red = Occupied spot).
* **Web Dashboard:** Clean web frontend displaying real-time parking occupancy synchronized via dynamic JSON output.

---

## 🏗️ System Architecture

The pipeline consists of two primary operational modes: **Selection Mode (Annotation)** and **Detection Mode (Inference)**.

### 1. Slot Selection & Annotation Flow

```mermaid
flowchart TD
    A[Run main.py selection URL/File] --> B[Fetch Frame & Resize]
    B --> C[Launch Tkinter Annotation GUI]
    C --> D[User Draws Parking Slot Rectangles]
    D --> E[Export Slot Coordinates to coords.txt]
```

### 2. Live Detection & Monitoring Flow

```mermaid
flowchart TD
    A[Run main.py detection URL/File] --> B[Load coords.txt & YOLOv8 Model]
    B --> C[Fetch Video / YouTube Frame Stream]
    C --> D[Image Normalization & Resizing]
    D --> E[YOLOv8 Model Inference]
    E --> F[Overlap / IoU Calculation per Slot]
    F --> G[Temporal Buffer - N-frame History]
    G --> H[Update is_free.json State]
    G --> I[Render Annotated Image Frame]
    H --> J[Live Web Dashboard Refresh]
```

---

## 📁 Repository Structure

```text
parking_detection/
├── main.py                             # Main CLI entry point (supports 'selection' and 'detection')
├── crop.py                             # Interactive Tkinter GUI for parking slot annotation
├── analyzing_parking_slots_main.py     # Core YOLO detection & slot occupancy calculation engine
├── image_processing_main.py            # Image normalization & preprocessing utilities
├── visualisation_parking_slots_main.py # Frame visualizer drawing color-coded slot overlays
├── get_frames.py                       # Frame grabber for local videos and image URLs
├── youtube_get.py                      # Frame extractor for live YouTube video streams
├── resizing.py                         # Frame scaling & ratio helper scripts
├── histogram_drawing.py                # Image analysis & histogram tools
├── train_model.py                      # Custom YOLOv8 model training script
├── coords.txt                          # Generated JSON file storing parking slot coordinates
├── models/                             # Model weights directory (.pt files)
│   └── model_rap4.pt                   # Pre-trained fine-tuned YOLOv8 weights
├── strona_internetowa/                 # Web application root
│   └── kod_strony/
│       ├── main.html                   # Interactive web dashboard interface
│       ├── style.css                   # Dashboard styling stylesheet
│       └── data/
│           └── is_free.json            # Real-time parking slot occupancy status JSON
└── tmp_files/                          # Runtime temporary folder for frames and logs
```

---

## 💻 Requirements & Installation

### 1. Prerequisites
* Python 3.8+
* Linux / macOS / Windows
* Tkinter support (required for the slot selection GUI)

### 2. Quick Setup

```bash
# Clone the repository
git clone https://github.com/Matuker/parking_detection.git
cd parking_detection

# (Optional) Create & activate a virtual environment
python3 -m venv venv
source venv/bin/activate  # On Linux/macOS
# venv\Scripts\activate   # On Windows

# Install required Python packages
pip install ultralytics opencv-python pillow yt-dlp numpy
```

*(Note for Ubuntu/Debian users: Install `python3-tk` if Tkinter is missing: `sudo apt install python3-tk`)*

---

## 📖 Usage Guide

Execution is handled via [`main.py`](file:///mnt/GAMMIX/Code%20Projekty/parking_detection/main.py) with two main subcommands.

### Step 1: Parking Slot Selection (`selection`)

Before running detection, define the parking slot coordinates on a representative frame or live stream.

```bash
python3 main.py selection <image_path_or_youtube_url>
```

**Examples:**
```bash
python3 main.py selection source-photos/parking.jpg
python3 main.py selection https://www.youtube.com/watch?v=EXAMPLE_ID
```

#### GUI Hotkeys in Selection Mode:
| Key / Input | Action |
| :--- | :--- |
| **Left Click + Drag** | Draw a rectangle box over a parking slot |
| **Arrow Keys (`Up` / `Down` / `Left` / `Right`)** | Fine-tune & nudge the selected bounding box position |
| **Spacebar (`Space`)** | Confirm and register current slot |
| **`n` Key** | Toggle spot status (Regular Slot ↔ Handicapped Spot) |
| **`s` Key** | Save all defined coordinates to `tmp_files/coords.txt` |
| **`q` Key** | Exit selection mode |

---

### Step 2: Real-Time Detection (`detection`)

Once `tmp_files/coords.txt` is generated, launch the real-time detection pipeline:

```bash
python3 main.py detection <image_path_or_youtube_url>
```

**Examples:**
```bash
python3 main.py detection source-photos/parking.jpg
python3 main.py detection https://www.youtube.com/watch?v=EXAMPLE_ID
```

During execution:
1. Annotated frames are generated and saved to `tmp_files/frame.jpg`.
2. Parking slot states are exported live to `strona_internetowa/kod_strony/data/is_free.json`.

---

## 🌐 Web Dashboard

The repository includes a web frontend located at `strona_internetowa/kod_strony/`.

1. Open [`main.html`](file:///mnt/GAMMIX/Code%20Projekty/parking_detection/strona_internetowa/kod_strony/main.html) in any modern browser.
2. The page dynamically polls `data/is_free.json` to present a live visual indicator of free versus occupied spots.

---

## 🧠 Custom Model Training

To train YOLOv8 on your own custom dataset:

1. Prepare your dataset in standard YOLO format.
2. Run the training script:
   ```bash
   python3 train_model.py
   ```
3. Move the output weights `.pt` into the `models/` directory.

---

## 📄 License

Distributed under the GPL License. See standard GPL guidelines for details.
