import sys
import time
import cv2
import numpy as np
from ffpyplayer.player import MediaPlayer

CHARS = " .:-=+*#%@"          # dark -> bright
COLS, CW, CH = 180, 6, 10     # detail level and character size
TINT = (200, 235, 220)        # text colour (Blue, Green, Red)
VIDEO = sys.argv[1] if len(sys.argv) > 1 else "eyes.mp4"

# draw each character once, then reuse it
tiles = np.zeros((len(CHARS), CH, CW), np.uint8)
for i, c in enumerate(CHARS):
    cv2.putText(tiles[i], c, (0, CH - 2), cv2.FONT_HERSHEY_SIMPLEX, 0.3, 255, 1)

cap = cv2.VideoCapture(VIDEO)
if not cap.isOpened():
    sys.exit("Could not open " + VIDEO)
fps = cap.get(cv2.CAP_PROP_FPS) or 30
cv2.namedWindow("ASCII", cv2.WINDOW_NORMAL | cv2.WINDOW_KEEPRATIO)
cv2.resizeWindow("ASCII", 320, 180)

player = MediaPlayer(VIDEO, ff_opts={"vn": True})   # sound only
start = time.time()
frames = 0

while True:
    ok, frame = cap.read()
    if not ok:
        break
    h, w = frame.shape[:2]
    rows = max(1, int(h / w * COLS * CW / CH))
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    small = cv2.equalizeHist(cv2.resize(gray, (COLS, rows)))
    idx = small.astype(int) * (len(CHARS) - 1) // 255
    img = tiles[idx].transpose(0, 2, 1, 3).reshape(rows * CH, COLS * CW)
    img = (img[..., None] / 255.0 * np.array(TINT)).astype(np.uint8)
    cv2.imshow("ASCII", img)

    frames += 1
    wait = max(1, int((frames / fps - (time.time() - start)) * 1000))
    if cv2.waitKey(wait) & 0xFF == ord("q"):
        break

cap.release()
player.close_player()
cv2.destroyAllWindows()