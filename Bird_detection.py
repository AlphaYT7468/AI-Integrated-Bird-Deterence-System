import os
import random
import pygame  # Library to play sounds
import torch
import cv2
import time
import threading
from picamera2 import Picamera2
import RPi.GPIO as GPIO

# GPIO pin setup
X_STEP_PIN = 17
X_DIR_PIN = 18
Y_STEP_PIN = 20
Y_DIR_PIN = 21
LASER_PIN = 22

GPIO.setmode(GPIO.BCM)
GPIO.setup([X_STEP_PIN, X_DIR_PIN, Y_STEP_PIN, Y_DIR_PIN, LASER_PIN], GPIO.OUT)
GPIO.output(LASER_PIN, GPIO.LOW)  # Initialize laser OFF

# Load the YOLOv5 model
model = torch.hub.load('ultralytics/yolov5', 'custom', path='best.pt')  # replace 'best.pt' with your model path

# Initialize Picamera2
picam2 = Picamera2()
picam2.preview_configuration.main.size = (640, 480)  # Set resolution
picam2.preview_configuration.main.format = "RGB888"  # Format
picam2.preview_configuration.align()
picam2.configure("preview")
picam2.start()

# Sound folders
DISTRESS_CALL_FOLDER = "/home/user/Distress call"  # Replace with the actual path
PREDATOR_CALL_FOLDER = "/home/user/New predator call"  # Replace with the actual path

# Initialize pygame mixer
pygame.mixer.init()

# Global variables
bird_detected = False
successful_detections = 0
system_paused = False

# Confidence threshold
CONFIDENCE_THRESHOLD = 0.7  # Only detect birds with confidence 0.9 or higher

# Motor movement function with immediate stop check
def move_stepper(step_pin, dir_pin, steps, delay, direction):
    global bird_detected, system_paused
    GPIO.output(dir_pin, GPIO.HIGH if direction == "forward" else GPIO.LOW)
    for _ in range(steps):
        if bird_detected or system_paused:
            print("Stopping stepper due to bird detection or system pause.")
            break
        GPIO.output(step_pin, GPIO.HIGH)
        time.sleep(delay)
        GPIO.output(step_pin, GPIO.LOW)
        time.sleep(delay)

# Oscillatory motion of the arm
def oscillate_steppers():
    global bird_detected, system_paused
    while True:
        if not bird_detected and not system_paused:
            print("No bird detected. Oscillating...")
            # Move Y-axis first
            move_stepper(X_STEP_PIN, X_DIR_PIN, steps=1000, delay=0.005, direction="forward")
            move_stepper(Y_STEP_PIN, Y_DIR_PIN, steps=1000, delay=0.005, direction="forward")
            move_stepper(Y_STEP_PIN, Y_DIR_PIN, steps=1000, delay=0.005, direction="backward")

            # Then move X-axis
            move_stepper(X_STEP_PIN, X_DIR_PIN, steps=1000, delay=0.005, direction="backward")
            move_stepper(Y_STEP_PIN, Y_DIR_PIN, steps=1000, delay=0.005, direction="forward")
            move_stepper(Y_STEP_PIN, Y_DIR_PIN, steps=1000, delay=0.005, direction="backward")
        elif system_paused:
            print("System paused. Oscillation stopped.")
        time.sleep(0.1)

# Sound deterrence function
def play_sound(folder):
    """
    Plays a random sound from the specified folder for 8 seconds only.
    """
    try:
        files = [f for f in os.listdir(folder) if f.endswith((".mp3", ".wav"))]
        if not files:
            print(f"No sound files found in {folder}.")
            return

        selected_file = random.choice(files)
        file_path = os.path.join(folder, selected_file)
        print(f"Playing sound: {file_path}")

        pygame.mixer.music.load(file_path)
        pygame.mixer.music.play()

        # Play the sound for 8 seconds only
        start_time = time.time()
        while pygame.mixer.music.get_busy():
            if time.time() - start_time >= 8:  # Stop after 8 seconds
                pygame.mixer.music.stop()
                print("Stopped sound after 8 seconds.")
                break
            time.sleep(0.1)  # Allow other processes to run

    except Exception as e:
        print(f"Error playing sound from {folder}: {e}")

# Bird detection function
def detect_birds():
    global bird_detected, successful_detections, system_paused
    while True:
        if system_paused:
            print("System paused. Bird detection halted.")
            time.sleep(1)
            continue

        # Capture frame from Picamera2
        frame = picam2.capture_array()

        # Detect objects in the frame
        results = model(frame)
        labels, cords = results.xyxyn[0][:, -1], results.xyxyn[0][:, :-1]

        # Check if bird is detected with sufficient confidence
        bird_found = False
        for i, label in enumerate(labels):
            confidence = cords[i][4]  # Confidence score of the detection
            if label == 0 and confidence >= CONFIDENCE_THRESHOLD:  # Assuming label 0 corresponds to 'bird'
                bird_found = True
                break

        if bird_found:
            if not bird_detected:
                bird_detected = True
                successful_detections += 1
                print(f"Bird detected! Activating deterrence. Detection count: {successful_detections}")
                GPIO.output(LASER_PIN, GPIO.HIGH)  # Activate laser
                time.sleep(0.5)  # Laser remains on briefly

                # Play distress call sound
                play_sound(DISTRESS_CALL_FOLDER)
                # Play predator call sound
                play_sound(PREDATOR_CALL_FOLDER)

                GPIO.output(LASER_PIN, GPIO.LOW)  # Turn off laser
                print("Deterrence complete. Resuming oscillation.")

                if successful_detections >= 3:
                    print("Three successful detections reached. Pausing system for 5 minutes.")
                    system_paused = True
                    time.sleep(300)  # Pause for 5 minutes
                    successful_detections = 0
                    system_paused = False
                    print("System resumed.")
        else:
            if bird_detected:
                bird_detected = False
                print("No bird detected. Resuming oscillation.")

        # Display the frame (optional)
        frame_with_boxes = plot_boxes((labels, cords), frame)
        cv2.imshow('YOLOv5 Detection', frame_with_boxes)

        # Break the loop on 'q' key press (optional for testing)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

# Function to plot bounding boxes (modified for confidence threshold)
def plot_boxes(results, frame):
    labels, cords = results
    n = len(labels)
    for i in range(n):
        row = cords[i]
        confidence = row[4]  # Extract confidence score
        if confidence >= CONFIDENCE_THRESHOLD:  # Only plot boxes with sufficient confidence
            x1, y1, x2, y2 = int(row[0]*640), int(row[1]*480), int(row[2]*640), int(row[3]*480)
            bgr = (0, 255, 0)  # Bounding box color
            label = f'{model.names[int(labels[i])]} {confidence:.2f}'  # Label with confidence
            cv2.rectangle(frame, (x1, y1), (x2, y2), bgr, 2)
            cv2.putText(frame, label, (x1, y1 - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.5, bgr, 2)
    return frame

# Main function to start the threads
def main():
    # Start oscillation in a separate thread
    oscillation_thread = threading.Thread(target=oscillate_steppers)
    oscillation_thread.daemon = True  # Ensure thread closes when main program ends
    oscillation_thread.start()

    # Start bird detection in the main thread
    detect_birds()

    # Cleanup when finished
    GPIO.cleanup()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
