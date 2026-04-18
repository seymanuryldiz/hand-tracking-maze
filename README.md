# Hand-Controlled Labyrinth Game

A fun, interactive Python game where you navigate a ball through a maze using your hand movements in front of a webcam. Built using **OpenCV** and **Google MediaPipe**.

## 🌟 Features
- **Real-time Hand Tracking**: Uses MediaPipe's Hand Landmarker to track your index finger.
- **Interactive Gameplay**: Control the blue ball by moving your finger.
- **Collision Detection**: Walls are solid; you must find the path to the green goal.
- **Automated Setup**: Automatically downloads the necessary AI model on the first run.

## 🛠️ Technologies Used
- **Python**
- **OpenCV**: Image processing and UI.
- **MediaPipe**: Hand landmark detection.
- **NumPy**: Matrix operations.

## 🚀 How to Run

1. **Clone the repository:**
   ```bash
   git clone https://github.com/YOUR_USERNAME/hand-tracking-maze.git
   cd hand-tracking-maze
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the game:**
   ```bash
   python main.py
   ```

## 🎮 How to Play
- Launch the script.
- Wait for your camera to open.
- Show your hand to the camera.
- Move your **index finger** to guide the blue ball toward the **green square**.
- Press `ESC` to exit the game.

## 📜 License
This project is open-source and available under the MIT License.
