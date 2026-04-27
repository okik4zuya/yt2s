import os
import json
import subprocess


def seconds_to_ffmpeg_time(seconds) -> str:
    seconds = float(seconds)  # <-- force conversion

    hours = int(seconds // 3600)
    minutes = int((seconds % 3600) // 60)
    secs = seconds % 60

    return f"{hours:02}:{minutes:02}:{secs:06.3f}"


def get_video_file(workspace):
    for f in os.listdir(workspace):
        if f.endswith((".webm", ".mp4", ".mkv")):
            return os.path.join(workspace, f)
    return None


def create_clips(workspace):
    plan_path = os.path.join(workspace, "shorts_plan.json")
    clips_dir = os.path.join(workspace, "clips")

    if not os.path.exists(plan_path):
        print("shorts_plan.json not found.")
        return

    video_file = get_video_file(workspace)
    if not video_file:
        print("No video file found.")
        return

    os.makedirs(clips_dir, exist_ok=True)

    with open(plan_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    clips = data.get("clips", [])

    if not clips:
        print("No clips found.")
        return

    for clip in clips:
        clip_number = clip["clip_number"]
        start_sec = clip["start"]
        end_sec = clip["end"]

        start = seconds_to_ffmpeg_time(start_sec)
        end = seconds_to_ffmpeg_time(end_sec)

        output_path = os.path.join(clips_dir, f"clip_{clip_number}.mp4")

        cmd = [
            "ffmpeg",
            "-y",
            "-i", video_file,
            "-ss", start,
            "-to", end,
            "-c:v", "libx264",
            "-c:a", "aac",
            "-preset", "fast",
            output_path
        ]

        print(f"Creating clip {clip_number} ({start_sec} → {end_sec})")
        subprocess.run(cmd)

    print("\nAll clips created successfully.")
