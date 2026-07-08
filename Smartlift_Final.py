import cv2
import requests
import base64
import time

# --- 1. CONFIGURATION ---
API_KEY = "5QmyATk42o1gdKeZ4zC3" 
MODEL_ID = "smart-lift-dispatcher/1"
URL = f"https://detect.roboflow.com/{MODEL_ID}?api_key={API_KEY}"

# --- 2. LIFT LOGIC ---
current_floor = "G"
stable_target = None
start_hold_time = 0
CONFIRMATION_TIME = 1.5 # Seconds to hold gesture

cap = cv2.VideoCapture(0)

print("🚀 SMART LIFT SYSTEM: ONLINE")
print("Using Direct API Mode for maximum stability.")

while cap.isOpened():
    success, frame = cap.read()
    if not success: break

    # Convert frame to Base64 for Roboflow
    _, buffer = cv2.imencode('.jpg', frame)
    img_str = base64.b64encode(buffer).decode('utf-8')

    # Call AI Brain
    try:
        response = requests.post(URL, data=img_str, 
                                 headers={"Content-Type": "application/x-www-form-urlencoded"}, 
                                 timeout=1)
        predictions = response.json().get("predictions", [])
    except Exception as e:
        predictions = []

    detected_now = None
    for res in predictions:
        if res['confidence'] > 0.5:
            detected_now = res['class']
            # Draw visual box
            x, y, w, h = int(res['x']), int(res['y']), int(res['width']), int(res['height'])
            cv2.rectangle(frame, (x-w//2, y-h//2), (x+w//2, y+h//2), (0, 255, 0), 2)
            cv2.putText(frame, f"FLOOR {detected_now}", (x, y-10), 1, 1.2, (0, 255, 0), 2)

    # Confirmation Logic
    if detected_now and detected_now == stable_target:
        if (time.time() - start_hold_time) > CONFIRMATION_TIME:
            current_floor = detected_now
    elif detected_now:
        stable_target = detected_now
        start_hold_time = time.time()
    else:
        stable_target = None

    # UI Overlay
    cv2.rectangle(frame, (0, 0), (280, 80), (0, 0, 0), -1)
    cv2.putText(frame, f"LIFT AT: {current_floor}", (10, 35), 1, 1.8, (255, 255, 255), 2)
    cv2.putText(frame, "AI ENGINE: ACTIVE", (10, 65), 1, 1, (0, 255, 0), 1)

    cv2.imshow("Smart Lift Demo", frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()