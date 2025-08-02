# Bird Detection and Deterrence System (Raspberry Pi + YOLOv5)

## Overview
This project is an **automated bird detection and deterrence system** designed to protect crops or sensitive areas from bird intrusion.  
It uses a **Raspberry Pi 4b **, **stepper motors**, a **laser module**, and **audio deterrent sounds** to scare away birds when detected by a **Custom trained YOLOv5 AI model** via the Raspberry Pi Camera.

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

## Software Requirements
- Python 3.x
- [YOLOv5](https://github.com/ultralytics/yolov5)
- PyTorch
- OpenCV
- Pygame
- Picamera2 library
- RPi.GPIO library

---


