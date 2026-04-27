import os
import subprocess
import re
import sys


def extract_video_id(url):
    match = re.search(r"(?:v=|youtu\.be/)([a-zA-Z0-9_-]+)", url)
    if match:
        return match.group(1)
    return None


def save_video_id(workspace, video_id):
    path = os.path.join(workspace, "video_id.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(video_id)


def download_flow(workspace, url, log=print):
    if not url:
        log("[Download] Invalid URL.")
        return False

    video_id = extract_video_id(url)
    if not video_id:
        log("[Download] Could not extract video ID.")
        return False

    output_template = os.path.join(workspace, "%(title)s.%(ext)s")

    command = [
        "yt-dlp",
        "-f", "bestvideo[ext=mp4]+bestaudio[ext=m4a]/mp4",
        "--merge-output-format", "mp4",
        "-o", output_template,
        url,
    ]

    log("[Download] Downloading...\n")

    flags = subprocess.CREATE_NO_WINDOW if sys.platform == "win32" else 0
    proc = subprocess.Popen(
        command,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
        bufsize=1,
        encoding="utf-8",
        errors="replace",
        creationflags=flags,
    )

    for line in proc.stdout:
        log(line.rstrip())

    proc.wait()

    if proc.returncode != 0:
        log(f"[Download] yt-dlp exited with code {proc.returncode}.")
        return False

    save_video_id(workspace, video_id)
    log(f"\n[Download] Video ID saved: {video_id}")
    log("[Download] Completed.")
    return True
