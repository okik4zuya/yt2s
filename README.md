# yt2s — YouTube to Shorts

A Windows desktop tool that converts YouTube videos into short-form vertical clips. Launched via a right-click context menu on a workspace folder, or run manually from the command line.

## Features

- Download YouTube videos via `yt-dlp`
- Fetch transcripts via `youtube-transcript-api`
- AI-powered clip planning using any OpenAI-compatible API
- Automatic trim list generation
- FFmpeg-based clip cutting
- CustomTkinter GUI with a log console

## Requirements

**System (must be on PATH):**
- Python 3.11+
- [`yt-dlp`](https://github.com/yt-dlp/yt-dlp)
- [`ffmpeg`](https://ffmpeg.org/)

**Python packages** (installed in `../venv` relative to project root):

```
customtkinter==5.2.2
openai==2.21.0
python-dotenv==1.2.1
youtube-transcript-api==1.2.4
yt-dlp==2025.01.26
```

Install:

```bash
python -m venv ../venv
..\venv\Scripts\pip install -r requirements.txt
```

## Setup

1. Copy `.env.example` to `.env` and fill in your API credentials:

```env
OPENAI_API_KEY=your_key_here
OPENAI_BASE_URL=https://api.openai.com/v1
```

`OPENAI_BASE_URL` can point to any OpenAI-compatible proxy.

2. Register the Windows right-click context menu entry:

```
register_tool.bat
```

To remove it:

```
unregister_tool.bat
```

## Usage

**Via context menu:** Right-click any folder in Windows Explorer and select the tool entry. The folder becomes the workspace.

**Manually:**

```bash
..\venv\Scripts\python.exe main.py "C:\path\to\workspace"
```

## Pipeline

Each step reads and writes files inside the workspace folder:

| Step | What it does | Output file(s) |
|------|-------------|----------------|
| 1. Download | Downloads the YouTube video | `video_id.txt`, raw video file |
| 2. Transcribe | Fetches the YouTube transcript | `transcript_{id}_{lang}.txt/.json` |
| 3. AI Planning | Sends transcript to AI, produces clip plan | `shorts_plan.txt` (review & rename to `.json`) |
| 4. Generate trim.txt | Converts clip plan to time ranges | `trim.txt` |
| 5. Generate transcription | Maps transcript segments to clips | `shorts_transcription.json` |
| 6. Clips | Cuts video into vertical clips via ffmpeg | `clips/clip_N.mp4` |

After step 3, manually review `shorts_plan.txt` and save it as `shorts_plan.json` before continuing.

## Configuration

Edit `config.json` to adjust output settings:

```json
{
  "short_resolution": "1080x1920",
  "subtitle_font_size": 48,
  "ai_model": "gpt-4o-mini"
}
```
