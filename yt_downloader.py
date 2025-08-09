import os
import subprocess
import sys

url = input("YouTube Video URL: ")
save_path = os.path.expanduser("~/Videos")

command = [
    sys.executable,
    "-m", "yt_dlp",
    "--no-playlist",  # <- Sirf ek video download karega
    "-f", "bestvideo+bestaudio/best",
    "--merge-output-format", "mp4",
    "-o", f"{save_path}/%(title)s.%(ext)s",
    url
]
try:
    subprocess.run(command, check=True)
    print(f"\n✅ Download Complete! Video saved in: {save_path}")
except subprocess.CalledProcessError:
    print("\n❌ Download failed. Please check the URL or internet connection.")
