# 👁️🔊 Sonic YOLO Vision Assistant

> **When vision becomes sound.**

What if a camera could do more than recognize what's in front of it?

What if it could **tell you**?

**Sonic YOLO Vision Assistant** combines real-time object detection with text-to-speech to create a small accessibility-oriented prototype that transforms visual information into audio feedback.

```text
       📷 WEBCAM
           │
           ▼
     ┌─────────────┐
     │   YOLOv8n   │
     │ Object      │
     │ Detection   │
     └──────┬──────┘
            │
       Detected Objects
            │
       ┌────┴─────┐
       ▼          ▼
   🟩 Visual    🔊 Voice
   Detection   Feedback
```

---

## 🌟 The Concept

Traditional object detection answers:

> **"What is in the image?"**

This project takes the next small step:

> **"What is in the image — and can I communicate it through sound?"**

The webcam provides the visual input, YOLOv8 identifies objects, OpenCV displays the detections, and `pyttsx3` announces recognized objects.

---

## ⚡ What Happens in Real Time?

Point the webcam at a scene.

The system continuously:

1. 📷 Captures a frame
2. 🔄 Mirrors the camera view
3. 🧠 Runs YOLOv8 inference
4. 🎯 Filters detections using a confidence threshold
5. 📦 Draws bounding boxes
6. 🏷️ Displays object labels and confidence
7. 🔊 Announces newly detected objects
8. ⏳ Waits before repeating the same announcement

```text
Camera Frame
     │
     ▼
Mirror Frame
     │
     ▼
YOLOv8 Prediction
     │
     ▼
Confidence > 0.50 ?
     │
    YES
     │
     ├──────────────► Draw Bounding Box
     │
     ├──────────────► Display Label
     │
     └──────────────► Voice Announcement
                              │
                              ▼
                        Cooldown Check
```

---

## 🔊 The "Don't Keep Repeating Yourself" System

Imagine pointing the camera at a chair.

Without any cooldown:

```text
Chair detected!
Chair detected!
Chair detected!
Chair detected!
Chair detected!
...
```

Not exactly pleasant. 😭

The application maintains a small memory of recently spoken objects:

```text
spoken_objects = {
    "person": last_time,
    "chair": last_time,
    "bottle": last_time
}
```

Each object has a **5-second speech interval**.

So if the system sees a bottle repeatedly:

```text
0s     🔊 "bottle detected"
1s     ─
2s     ─
3s     ─
4s     ─
5s     🔊 "bottle detected"
```

This makes the voice feedback substantially less repetitive.

---

## 🧠 Inside the Detection Loop

The core processing pipeline looks like this:

```text
                  ┌──────────────┐
                  │    Webcam    │
                  └──────┬───────┘
                         │
                         ▼
                  ┌──────────────┐
                  │ OpenCV Frame │
                  └──────┬───────┘
                         │
                         ▼
                  ┌──────────────┐
                  │    YOLOv8    │
                  │    YOLOv8n   │
                  └──────┬───────┘
                         │
                  ┌──────┴──────┐
                  │             │
                  ▼             ▼
             Bounding Box    Class ID
                  │             │
                  └──────┬──────┘
                         │
                         ▼
                 Confidence Check
                         │
                         ▼
                  Detected Label
                    /          \
                   /            \
                  ▼              ▼
          🟩 OpenCV UI       🔊 pyttsx3
```

---

## 🎯 Detection Threshold

The current implementation uses:

```python
conf_threshold = 0.5
```

Only predictions above this confidence threshold are processed.

Conceptually:

```text
Confidence
    │
1.0 ┤                 ✅
    │
0.8 ┤             ✅
    │
0.5 ┼───────────── Threshold
    │
0.3 ┤    ❌
    │
0.0 ┤ ❌
    └────────────────────
```

This helps reduce low-confidence detections from reaching the visual and audio output.

---

## 👁️ Visual Feedback

Detected objects are rendered directly onto the live webcam feed.

Each detection includes:

* Bounding box
* Object class
* Confidence score

For example:

```text
┌────────────────────────────────────┐
│                                    │
│       ┌───────────────┐            │
│       │               │            │
│       │    PERSON     │            │
│       │               │            │
│       └───────────────┘            │
│            person 0.91             │
│                                    │
└────────────────────────────────────┘
```

The application window is titled:

```text
HD Live Detection (YOLOv8 with Voice)
```

---

## 🔊 Voice Layer

The visual prediction is converted into a simple spoken message:

```text
Detected class
      │
      ▼
"person"
      │
      ▼
"person detected"
      │
      ▼
   pyttsx3
      │
      ▼
    🔊 Audio
```

The speech rate is configured to **150 words per minute**.

Because `pyttsx3` is used, speech synthesis happens locally through the installed system voice engine.

---

## 🧩 Technology Stack

| Technology | Purpose                        |
| ---------- | ------------------------------ |
| 🐍 Python  | Application logic              |
| 🧠 YOLOv8n | Real-time object detection     |
| 👁️ OpenCV | Webcam capture & visualization |
| 🔊 pyttsx3 | Text-to-speech                 |
| ⏱️ `time`  | Speech cooldown tracking       |

---

## 📁 Project Structure

```text
sonic-yolo-vision-assistant/
│
├── 🧠 vision_voice.py
│   └── Detection + voice pipeline
│
├── 📦 requirements.txt
│
├── 🚫 .gitignore
│
└── 📖 README.md
```

The YOLOv8 model weights are downloaded/managed through the Ultralytics workflow when the model is initialized.

---

## 🚀 Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/taniiishaa/sonic-yolo-vision-assistant.git
cd sonic-yolo-vision-assistant
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

The project requires:

```text
ultralytics
opencv-python
pyttsx3
```

### 3. Run

```bash
python vision_voice.py
```

Your webcam should open and live detections will begin.

---

## 🎮 Controls

| Action           | Control               |
| ---------------- | --------------------- |
| Start detection  | Run the Python script |
| View detections  | Webcam window         |
| Hear detections  | System audio          |
| Stop application | Press `q`             |

---

## ♿ Accessibility Direction

The most interesting aspect of this project isn't simply that it detects objects.

It's the **interaction model**:

```text
Visual World
     │
     ▼
Computer Vision
     │
     ▼
Object Understanding
     │
     ▼
Audio Description
     │
     ▼
Human Interaction
```

This creates a foundation for accessibility-oriented computer vision applications where information normally presented visually can also be communicated through audio.

### Potential scenarios

* 🏠 Identifying common objects around a room
* 🎓 Educational object-recognition demonstrations
* 🧪 Computer-vision experiments
* ♿ Exploring assistive technology concepts
* 🔊 Audio feedback for detected objects

> **Important:** This is a prototype and should not be treated as a safety-critical or clinically validated assistive device.

---

## 🧪 A Small Experiment in Multimodal AI

This project sits at the intersection of two different interfaces:

```text
        👁️ SEE
          │
          ▼
     YOLOv8 Model
          │
          ▼
     Object Label
          │
          ▼
        🔊 HEAR
```

The model doesn't generate a natural-language description of an entire scene. Instead, it converts detected object classes into concise audio announcements.

That makes the project a simple but meaningful example of **bridging computer vision with another human-computer interaction channel**.

---

## ⚠️ Current Limitations

There are several important boundaries to the current implementation.

### Model limitations

The project uses the pretrained **YOLOv8n** model rather than a custom-trained model.

Therefore, it is limited to the object categories learned by that pretrained model.

### Audio limitations

The voice output is currently simple:

```text
"person detected"
"chair detected"
"bottle detected"
```

It does not currently understand spatial relationships such as:

> "A person is standing to your left."

### Performance limitations

The script requests a 1920×1080 webcam resolution, but actual camera resolution and inference speed depend on the available hardware.

### Accessibility limitations

This should be considered a **prototype demonstrating an accessibility concept**, not a replacement for specialized assistive technology.

---

## 🔮 What Could Come Next?

The current prototype creates a strong foundation for more intelligent audio-guided vision.

### Version 2

```text
YOLOv8
   │
   ├── Object Detection
   ├── Position Estimation
   └── Distance Estimation
            │
            ▼
      Scene Understanding
            │
            ▼
        Voice Guidance
```

Possible improvements:

* 📍 Left / center / right object positioning
* 📏 Approximate distance estimation
* 🧠 Scene-level descriptions
* 🔊 Prioritized voice alerts
* 🗣️ Natural-language descriptions
* 🎯 User-selectable object classes
* 📱 Mobile deployment
* ⚡ GPU acceleration
* 🤖 Integration with vision-language models

A future version could evolve from:

> **"Bottle detected."**

toward:

> **"A bottle is visible slightly to your right."**

That would represent a much deeper level of scene understanding.

---

## 💭 The Bigger Idea

Computer vision traditionally asks:

> **Can a machine see?**

Accessibility asks a different question:

> **Can the machine communicate what it sees in a useful way?**

This project explores that second question.

It starts with a webcam, a pretrained YOLO model, and a text-to-speech engine—but the underlying idea is much bigger:

**Vision → Understanding → Communication**

---

<p align="center">

### 👁️ See the world.

### 🧠 Understand it.

### 🔊 Make it audible.

</p>
