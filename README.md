##  Smart Session – Student Engagement & Proctoring Prototype

## Overview

- This project is a full-stack prototype that captures a student’s video feed, analyzes behavior in real time, and provides actionable insights for monitoring engagement and exam integrity.

- The system is designed to be explainable, low-latency, and non-invasive, focusing on rule-based logic rather than black-box predictions.

## Features
 1. Student Video Capture

- Webcam access through the browser

- One frame captured per second to reduce CPU load

- Frames sent to backend for analysis

2. Proctoring (Integrity Checks)

- No face detected → Proctor alert

- Multiple faces detected → Proctor alert

- Ensures student presence before any behavior analysis

3. Gaze Tracking

- Gaze direction classified as: left, right, up, down, or center

- Uses facial landmarks (eyes and nose)

- Time-based logic: continuous gaze away for more than 4 seconds triggers an alert

4. Confusion Detection

- Confusion is not predicted by an emotion model

- Defined using explainable facial landmark rules:

- Eyebrow distance (furrowed brows)

- Mouth neutrality (not smiling)

- Head tilt

- Confusion is flagged only when multiple signals occur together

5. Real-Time Analysis

- Backend processes frames immediately

- JSON output includes:

- face count

- proctoring status

- gaze direction

- confusion state

## Tech Stack
- Frontend

- HTML

- JavaScript (Web Camera API)

## Backend

- Python

- Flask (API server)
 
- Flask-CORS (cross-origin communication)

- Computer Vision

- OpenCV (image decoding)

- MediaPipe (face detection and facial landmarks)

- NumPy (image data handling)

## Run Instructions
- pip install -r requirements.txt

- python app.py

- Open student.html in a browser and allow camera access.

## Key Design Choice

- Confusion and proctoring are detected using rule-based facial landmark logic for explainability instead of black-box emotion models.

