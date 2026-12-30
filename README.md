# ASCII-VIDEO-CONVERTER
# ASCII Video Player

Turn any video into live ASCII art, **with sound**, using Python.

## ✨ Features

- Plays any MP4 video as ASCII characters
- Plays the video's audio along with it
- Resizable window
- One short, beginner-friendly Python file

## 🚀 Getting Started

### 1. Install Python

Download **Python 3.13** from [python.org](https://www.python.org/downloads/).

### 2. Download this project

Click **Code → Download ZIP** and extract it, or clone it:

```bash
git clone https://github.com/YOUR-USERNAME/ascii-video-player.git
cd ascii-video-player
```

### 3. Install the libraries

```bash
py -3.13 -m pip install -r requirements.txt
```

### 4. Run it

Copy your video into the project folder, then run:

```bash
py -3.13 ascii_video.py yourvideo.mp4
```

Press **Q** to quit.

## ⚙️ Customise

Edit these values in `ascii_video.py`:

| Setting | What it does | Example |
|---|---|---|
| `COLS` | Detail level (higher is sharper but slower) | `240` |
| `TINT` | Text colour in Blue, Green, Red order | `(0, 255, 0)` |
| `CHARS` | Characters from dark to bright | `" .:-=+*#%@"` |
| `cv2.resizeWindow` | Starting window size | `480, 270` |

## 🧠 How It Works

1. OpenCV reads the video one frame at a time.
2. Each frame is shrunk and turned into greyscale.
3. Every pixel is replaced with a character based on its brightness.
4. The characters are drawn in a window while `ffpyplayer` plays the sound.

## 🛠️ Troubleshooting

| Problem | Fix |
|---|---|
| `No module named ...` | Run the install command in step 3 again |
| `Could not open` the video | Check the file name and folder |
| No sound | Check that the video has audio and your laptop isn't muted |
| Video is slow | Lower `COLS` to `120` |

## 📂 Project Structure

```
ascii-video-player/
├── ascii_video.py
├── requirements.txt
└── README.md
```

## 👤 Author

**Subham Maity**, BCA student at Centurion University

⭐ If you like this project, give it a star!
