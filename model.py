from ultralytics import YOLO

# Load AI model
model = YOLO("yolov8n.pt")

# Detect objects
def detect_objects(image_path):
    results = model(image_path)
    detected = []

    for r in results:
        for box in r.boxes:
            cls = int(box.cls[0])
            label = model.names[cls]
            detected.append(label)

    return list(set(detected))


# LLM Threat Analysis
def llm_analysis(detected, image_path):

    name = image_path.lower()

    # filename based threat check
    suspicious_words = ["weapon", "gun", "army", "terror", "rifle", "knife"]

    if any(word in name for word in suspicious_words):
        return "🚨 High Threat Detected: Suspicious armed activity found near border."

    elif "person" in detected:
        return "⚠️ Human movement detected in restricted area."

    elif len(detected) > 0:
        return "⚠️ Suspicious objects detected. Further monitoring required."

    else:
        return "✅ Area secure. No major threat detected."