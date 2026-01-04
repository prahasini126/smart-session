from flask import Flask, request, jsonify
from flask_cors import CORS
import cv2
import numpy as np
import mediapipe as mp
import time

app = Flask(__name__)
CORS(app)


mp_face_det = mp.solutions.face_detection
face_detector = mp_face_det.FaceDetection(0, 0.5)

mp_mesh = mp.solutions.face_mesh
face_mesh = mp_mesh.FaceMesh(refine_landmarks=True)


gaze_away_start = None

@app.route("/")
def home():
    return "Server is running"

@app.route("/analyze", methods=["POST"])
def analyze():
    global gaze_away_start

    uploaded_file = request.files.get("frame")
    if not uploaded_file:
        return jsonify({"error": "no frame"})

    img_bytes = np.frombuffer(uploaded_file.read(), np.uint8)
    image = cv2.imdecode(img_bytes, cv2.IMREAD_COLOR)
    if image is None:
        return jsonify({"error": "invalid image"})

    rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

    
    face_results = face_detector.process(rgb)
    face_count = 0
    if face_results.detections:
        face_count = len(face_results.detections)

    
    status = "normal"
    if face_count == 0:
        status = "proctor_no_face"
    elif face_count > 1:
        status = "proctor_multiple_faces"

    gaze = "center"
    confused = False

    
    if face_count == 1:
        mesh_results = face_mesh.process(rgb)
        if mesh_results.multi_face_landmarks:
            landmarks = mesh_results.multi_face_landmarks[0].landmark

           
            left_eye = landmarks[33]
            right_eye = landmarks[263]
            nose = landmarks[1]

            eye_x = (left_eye.x + right_eye.x) / 2
            eye_y = (left_eye.y + right_eye.y) / 2

            if eye_x < nose.x - 0.03:
                gaze = "left"
            elif eye_x > nose.x + 0.03:
                gaze = "right"
            elif eye_y < nose.y - 0.03:
                gaze = "up"
            elif eye_y > nose.y + 0.05:
                gaze = "down"
            else:
                gaze = "center"

          
            if gaze != "center":
                if gaze_away_start is None:
                    gaze_away_start = time.time()
                elif time.time() - gaze_away_start > 4:
                    status = "proctor_gaze_away"
            else:
                gaze_away_start = None

           
            brow_left = landmarks[70].y
            brow_right = landmarks[300].y
            mouth_left = landmarks[61].y
            mouth_right = landmarks[291].y

            brow_diff = abs(brow_left - brow_right)
            mouth_diff = abs(mouth_left - mouth_right)

            if brow_diff < 0.01 and mouth_diff < 0.01:
                confused = True

    print("Faces:", face_count, "Gaze:", gaze, "Status:", status, "Confused:", confused)

    return jsonify({
        "face_count": face_count,
        "status": status,
        "gaze": gaze,
        "confused": confused
    })

if __name__ == "__main__":
    app.run(debug=True)


