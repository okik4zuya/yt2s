import json
import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY"),
    base_url=os.getenv("OPENAI_BASE_URL")
)


AVAILABLE_MODELS = [
    "claude-sonnet-4-5",
    "gpt-4o",
    "gpt-4o-mini",
    "gpt-5",
    "gpt-5-mini",
    "gpt-5-nano",
    "gemini/gemini-2.0-flash",
    "gemini/gemini-2.5-flash"
]

def choose_model():
    print("\nChoose AI Model:\n")

    for i, model in enumerate(AVAILABLE_MODELS, start=1):
        print(f"{i}. {model}")

    while True:
        try:
            choice = int(input("\nSelect model number: "))
            if 1 <= choice <= len(AVAILABLE_MODELS):
                selected = AVAILABLE_MODELS[choice - 1]
                print(f"\nSelected model: {selected}")
                return selected
        except:
            pass

        print("Invalid selection. Try again.")

def load_transcript_json(workspace, video_id):
    for file in os.listdir(workspace):
        if file.startswith(f"transcript_{video_id}") and file.endswith(".json"):
            path = os.path.join(workspace, file)
            with open(path, "r", encoding="utf-8") as f:
                return json.load(f)
    return None

def format_transcript_for_ai(transcript_json):
    formatted = ""

    for segment in transcript_json:
        start = segment.get("start", 0)
        text = segment.get("text", "")

        formatted += f"[{start:.2f}s] {text}\n"

    return formatted



def save_clips_txt(workspace, clips):
    path = os.path.join(workspace, "clips.txt")

    with open(path, "w", encoding="utf-8") as f:
        for clip in clips:
            f.write(f"{clip['start']} {clip['end']}\n")

    return path


def save_shorts_json(workspace, data):
    path = os.path.join(workspace, "shorts.json")

    with open(path, "w", encoding="utf-8") as f:
        json.dump(data["shorts"], f, indent=4, ensure_ascii=False)

    return path


def call_ai_planner(transcript_text, model_name):

    prompt = f"""
You are a professional viral short-form video editor.

Below is a YouTube transcript with timestamps.

Your task:
1. Select the best viral clips (5-10 seconds each).
2. Provide start and end timestamps.
3. Create engaging YouTube Shorts metadata. 1 shorts 30 seconds max and may contains 1 or more clips.

Return STRICT JSON in this format. Don't add markdown code like ```json, simply return JSON.

{{
  "clips": [
    {{
      "clip_number": 1,
      "start": "SS.mmm",
      "end": "SS.mmm",
      "reason": "Why this clip works",
    }}
  ],
  "shorts": [
    {{
      "short_number": 1,
      "title": "Viral Title",
      "clips_used": [1],
      "transcription": "Clean stitched transcript",
      "description": "SEO optimized description",
      "music": "Suggested music mood",
      "notes": "Editing instructions",
    }}
  ]
}}

Transcript:
{transcript_text}
"""

    response = client.chat.completions.create(
        model=model_name,
        messages=[
            {"role": "system", "content": "You are a viral content strategist."},
            {"role": "user", "content": prompt}
        ],
        temperature=0.7
    )

    return response.choices[0].message.content

def plan_clips_and_shorts(workspace, video_id):

    transcript_json = load_transcript_json(workspace, video_id)

    if not transcript_json:
        print("Transcript JSON not found.")
        return False

    transcript_text = format_transcript_for_ai(transcript_json)

    model_name = choose_model()

    print("\nGenerating AI plan...\n")

    ai_raw = call_ai_planner(transcript_text, model_name)

    output_path = os.path.join(workspace, "shorts_plan.txt")

    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ai_raw)

    print(f"\nAI plan saved to:\n{output_path}")
    print("\n⚠ Please edit and convert it into proper JSON before proceeding to execution phase.")

    return True


