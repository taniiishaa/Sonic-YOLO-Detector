# 👁️ Sonic-YOLO-Detector : AI-Powered Audio Narrator

![Python](https://img.shields.io/badge/python-3670A0?style=for-the-badge&logo=python&logoColor=ffdd54)
![YOLOv8](https://img.shields.io/badge/YOLOv8-00FFFF?style=for-the-badge&logo=unrealengine&logoColor=white)
![OpenCV](https://img.shields.io/badge/OpenCV-5C3EE8?style=for-the-badge&logo=opencv&logoColor=white)

> **"Bridging the gap between seeing and hearing through Artificial Intelligence."**

Sonic-YOLO-Detector is a real-time computer vision application that identifies objects in a video stream and narrates them out loud. Designed with accessibility in mind, it turns a standard webcam into an intelligent pair of eyes for the visually impaired.

---

## 🌟 Key Features

* **⚡ Lightning Fast Detection:** Uses the state-of-the-art **YOLOv8** (You Only Look Once) model for near-instant object recognition.
* **🗣️ Natural Voice Feedback:** Integrated with **Pyttsx3** to provide clear audio descriptions of the environment.
* **🧠 Intelligent Memory:** Features a "smart-cooldown" system—the AI remembers what it just said so it doesn't repeat itself annoyingly.
* **📐 Precise Visualization:** Draws high-definition bounding boxes and confidence scores in real-time.
* **📸 Mirror Mode:** Automatically flips the feed for a more natural user experience.

---

## 🛠️ The Tech Stack

| Component | Technology | Role |
| :--- | :--- | :--- |
| **Engine** | `YOLOv8n` | The neural network brain that detects 80+ object classes. |
| **Vision** | `OpenCV` | Handles HD video capture and UI rendering. |
| **Voice** | `Pyttsx3` | Converts text labels into synthesized human speech. |
| **Language** | `Python` | The glue that connects the AI to the hardware. |

---

## 🚀 Getting Started

### 1. Clone the Vision
```bash
git clone [https://github.com/taniiishaa/Sonic-YOLO-Detector.git](https://github.com/taniiishaa/Sonic-YOLO-Detector.git)
cd Sonic-YOLO-Detector
```
### 2. Prepare the Environment
```bash
pip install -r requirements.txt
```

### 3. Launch the AI
```bash
python vision_voice.py
```

## 🎮 How to Use

- Startup: The program will open your webcam.
- Detection: Point the camera at any object (Phone, Cup, Person, etc.).
- Listen: The AI will announce the object's name if it hasn't mentioned it in the last 5 seconds.
- Exit: Simply press the 'q' key on your keyboard to close the application.

## 💡 Use Cases
- Accessibility: Assisting visually impaired individuals in identifying household objects.
- Education: Teaching children object names through visual and auditory reinforcement.
- Security: Auditory alerts for specific detected objects in a restricted area.
