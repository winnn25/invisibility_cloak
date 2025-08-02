# Invisibility Cloak

A simple and fun computer vision project using OpenCV and Python that makes you invisible 
like Harry Potter! Now with voice control to toggle using "cloak on" and "cloak off".

## Features
- Real-time webcam processing
- Red cloak detection
- Google Speech Recognition
- Voice-controlled toggle

## Run Instructions

1. Clone this repo
2. Install dependencies:
    ```
    pip install -r requirements.txt
    ```
3. Run the script:
    ```
    python cloak.py
    ```

## How It Works

- The script captures the background automatically after 2 seconds.
- Wear or take a red cloak or cloth.
- Say "cloak on” to activate invisibility.
- Say “cloak off” to disable it.
- Press `q` to exit.

## Requirements
- OpenCV
- NumPy
- SpeechRecognition
- PyAudio
