import json
import os
import re
from urllib.parse import urlparse, parse_qs
from youtube_transcript_api import YouTubeTranscriptApi


LANGUAGE_OPTIONS = {
    "English": "en",
    "Indonesian": "id",
    "Japanese": "ja",
    "Korean": "ko",
    "Chinese": "zh",
}


def extract_video_id(url_or_id: str) -> str | None:
    url_or_id = url_or_id.strip()
    if not url_or_id:
        return None
    parsed = urlparse(url_or_id)
    if parsed.scheme in ("http", "https"):
        if "youtu.be" in parsed.netloc:
            vid = parsed.path.lstrip("/").split("/")[0]
            return vid or None
        qs = parse_qs(parsed.query)
        if "v" in qs:
            return qs["v"][0]
        return None
    if re.match(r'^[A-Za-z0-9_-]{11}$', url_or_id):
        return url_or_id
    return None


def fetch_transcript(video_id: str, language_code: str):
    ytt_api = YouTubeTranscriptApi()
    return ytt_api.fetch(video_id, languages=[language_code])


def save_transcript(workspace: str, video_id: str, transcript, language_name: str):
    txt_path = os.path.join(workspace, f"transcript_{video_id}_{language_name}.txt")
    json_path = os.path.join(workspace, f"transcript_{video_id}_{language_name}.json")

    with open(txt_path, "w", encoding="utf-8") as f:
        for snippet in transcript:
            f.write(snippet.text + "\n")

    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(transcript.to_raw_data(), f, indent=4, ensure_ascii=False)

    return txt_path, json_path


def load_video_id(workspace):
    path = os.path.join(workspace, "video_id.txt")
    if not os.path.exists(path):
        return None
    with open(path, "r", encoding="utf-8") as f:
        return f.read().strip()


def transcribe_video(workspace: str, language_code: str = "en", video_id: str = None, log=print):
    if not video_id:
        video_id = load_video_id(workspace)

    if not video_id:
        log("[Transcribe] No video ID provided and video_id.txt not found.")
        return None

    log(f"[Transcribe] Video ID: {video_id}")

    language_name = next(
        (name for name, code in LANGUAGE_OPTIONS.items() if code == language_code),
        language_code,
    )

    try:
        transcript = fetch_transcript(video_id, language_code)
        txt_path, json_path = save_transcript(workspace, video_id, transcript, language_name)
        log("[Transcribe] Transcript saved:")
        log(f"  {txt_path}")
        log(f"  {json_path}")
        return video_id
    except Exception as e:
        log(f"[Transcribe] Error: {e}")
        return None
