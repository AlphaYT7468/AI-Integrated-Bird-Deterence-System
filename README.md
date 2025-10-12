# Bird Detection and Deterrence System (Raspberry Pi + YOLOv5)

## Overview
This project is an **automated bird detection and deterrence system** designed to protect crops or sensitive areas from bird intrusion.  
It uses a **Raspberry Pi 4b **, **stepper motors**, a **laser module**, and **audio deterrent sounds** to scare away birds when detected by a **Custom trained YOLOv5 AI model** via the Raspberry Pi Camera.

## 3D Modelling and Design 
The 3d designing, modelling and simulations of this project was conducted and overseen  by a fellow colleague **Zaccheaus Afolabi** with username **Zaccheaus90**.
The designs and files are available in the repository.

### Images
Here are render previews of the 3D-printed bird scarer assembly and mechanism. High-resolution CAD files and STLs are available under `3d Models and design/`.

![Front render](images/IMG_5957.JPG)
_*Front view — CAD render of the assembled unit.*_

![Side render](images/IMG_5976.JPG)
_*Side view — base and vertical column details.*_

### Project photos
Below are real photos of the assembled prototype (captured during testing). These images are stored in the `images/` folder.

![Photo 1 - Assembling](images/IMG_5961.JPG)
_*Prototype front view — with base and electronics enclosure visible.*_

![Photo 2 - close top](images/IMG_5968.JPG)
_*Top/column close-up — shows vertical guide rods and upper mount.*_

![Photo 3 - arm detail](images/IMG_5964.JPG)
_*Arm and camera/laser housing detail.*_

![Photo 4 - base angle](images/IMG_5962.JPG)
_*Angled view — base, stepper mount and wiring.*_

![Photo 5 - side](images/IMG_5966.JPG)
_*Side view — final assembly in testing setup.*_

At the start of the system, it commences the oscillation of the stepper  motors to scan the environment for birds. When a bird is detected with a **confidence score of 0.7 or higher**, the system:
1. Stops oscillation of the motors.
2. Activates a laser for a short period.
3. Plays a random sound from a *distress call* folder which contains distress calls/ sounds of several species of birds.
4. Plays a random sound from a *predator call* folder which contains predator calls/ sounds of several species of birds.
5. Resumes oscillation if no bird is detected.

After **three successful detections**, the system pauses for **5 minutes** before resuming.

---

## Features
- **High-confidence detection** using YOLOv5 (confidence threshold set to `0.9`).
- **Dual deterrence**: Laser + sound playback.
- **Stepper motor oscillation** for wide-area coverage.
- **Randomized sound playback** from two folders: distress calls and predator calls.
- **Automatic pause/resume** after multiple detections.

---

## Hardware Requirements
- Raspberry Pi (with Python 3 installed)
- Raspberry Pi Camera (compatible with Picamera2 Library)
- 2 Stepper motors + drivers
- Laser module (GPIO controlled)
- Speakers (connected to Raspberry Pi through the aux port(3.5mm jack))
- Relay modules or direct GPIO motor control (depending on motor driver)
- Wiring and power supply for motors and laser

---

## Wiring Diagram

| Component      | Pin Number (BCM) | Function              |
|----------------|------------------|-----------------------|
| X Stepper Step | 17               | Step signal (X-axis)  |
| X Stepper Dir  | 18               | Direction (X-axis)    |
| Y Stepper Step | 20               | Step signal (Y-axis)  |
| Y Stepper Dir  | 21               | Direction (Y-axis)    |
| Laser Module   | 22               | Laser ON/OFF control  |


## Software Requirements
- Python 3.x
- [YOLOv5](https://github.com/ultralytics/yolov5)
- PyTorch
- OpenCV
- Pygame
- Picamera2 library
- RPi.GPIO library

---

## Installation

1. **Update your Raspberry Pi packages:**
   ```bash
   sudo apt update && sudo apt upgrade -y
   ```
2. **Install system dependencies:**
   ```bash
   sudo apt install python3-pip python3-opencv python3-picamera2 libatlas-base-dev -y
   sudo apt install python3-pygame
   ```
3. **Clone YOLOv5 repository:**
   ```bash
   git clone https://github.com/ultralytics/yolov5
   cd yolov5
   pip install -r requirements.txt
   ```
4. **Install additional Python libraries:**
   ```bash
   pip install pygame torch torchvision torchaudio RPi.GPIO
   ```

## How to Run the Code
1. **Navigate to your project directory:**
   ```bash
   cd /path/to/project
   ```
2. **Run the python script:**
   ```bash
   python3 Bird_detection.py
   ```





