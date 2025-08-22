# Asteroid Collision Alert System (Demo)

## Description:
This is a simple simulation of a space system that detects asteroid collisions using video input.
It provides a text-to-speech alert and overlays the warning on the video feed.

## Requirements:
- Python 3.x
- OpenCV: `pip install opencv-python`
- pyttsx3: `pip install pyttsx3`

## How to Run:
1. Install the required packages.
2. Place a 1K resolution space scene video in the same folder as the script and name it `space_scene_sample.mp4`.
3. Run the script:
   ```
   python asteroid_collision_alert.py
   ```

## Note:
This is a demo. The asteroid detection is simulated based on frame number. You can integrate real object detection models like YOLO in the future.
