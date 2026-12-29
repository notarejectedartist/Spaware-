import cv2
import numpy as np
import pyautogui
import datetime
import subprocess
import os
from dotenv import load_dotenv

load_dotenv()


width, height = pyautogui.size()
fps = 15

timestamp = datetime.datetime.now().strftime("%Y.%m.%d.%H.%M")
filename = f"{timestamp}.mp4"
fourcc = cv2.VideoWriter_fourcc(*"mp4v")
out = cv2.VideoWriter(filename, fourcc, fps, (width, height))


os.makedirs("recordings", exist_ok=True)
filename = f"recordings/{timestamp}.mp4"

RTMP_URL = os.getenv("RTMP_URL")
if not RTMP_URL:
    raise ValueError("RTMP_URL not found — check your .env file")

ffmpeg_cmd = [
    "ffmpeg", "-y",
    "-f", "rawvideo", "-vcodec", "rawvideo",
    "-pix_fmt", "bgr24", "-s", f"{width}x{height}",
    "-r", str(fps), "-i", "-",
    "-c:v", "libx264", "-pix_fmt", "yuv420p",
    "-preset", "veryfast", "-f", "flv",
    RTMP_URL,
]

ffmpeg_process = subprocess.Popen(ffmpeg_cmd, stdin=subprocess.PIPE)

print(f"Recording + streaming live... Press Ctrl+C to stop. Local file: {filename}")

try:
    while True:
        img = pyautogui.screenshot()
        frame = np.array(img)
        frame = cv2.cvtColor(frame, cv2.COLOR_RGB2BGR)
        out.write(frame)
        ffmpeg_process.stdin.write(frame.tobytes())
except KeyboardInterrupt:
    print("Stopping...")
finally:
    out.release()
    ffmpeg_process.stdin.close()
    ffmpeg_process.wait()
    cv2.destroyAllWindows()
    print(f"Saved locally to {filename}")