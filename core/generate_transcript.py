import json
import os

# -------------------------
# Helper functions
# -------------------------

def clip_contains_transcript(clip_start, clip_end, transcript_start, transcript_end):
    """Check if transcript segment overlaps with clip."""
    return not (transcript_end < clip_start or transcript_start > clip_end)

def choose_file(files, prompt):
    """Let user select a file from a list."""
    print(f"\nAvailable {prompt} files:")
    for i, f in enumerate(files):
        print(f"{i+1}. {f}")
    while True:
        choice = input(f"Select {prompt} file (1-{len(files)}): ")
        if choice.isdigit() and 1 <= int(choice) <= len(files):
            return files[int(choice)-1]
        else:
            print("Invalid choice, try again.")

def generate_transcript(workspace):
    # -------------------------
    # List JSON files in current directory
    # -------------------------

    json_files = [f for f in os.listdir(workspace) if f.endswith(".json")]
    if not json_files:
        print("No JSON files found in current directory.")
        exit()

    # -------------------------
    # Choose transcript and shorts plan files
    # -------------------------

    transcript_file = choose_file(json_files, "transcript")
    shorts_plan_file = choose_file(json_files, "shorts plan")

    # -------------------------
    # Load JSON files
    # -------------------------

    with open(transcript_file, "r", encoding="utf-8") as f:
        transcript_data = json.load(f)

    with open(shorts_plan_file, "r", encoding="utf-8") as f:
        shorts_plan = json.load(f)
    
    # -------------------------
    # Merge transcript per short
    # -------------------------

    shorts_transcripts=[]
    for short in shorts_plan.get("shorts", []):
        short_transcripts = []

        # Get all clips used in this short
        clips_used_numbers = short.get("clips_used", [])
        clips = [c for c in shorts_plan.get("clips", []) if c["clip_number"] in clips_used_numbers]

        for clip in clips:
            clip_start = float(clip["start"])
            clip_end = float(clip["end"])

            # Find transcript lines that overlap with this clip
            for line in transcript_data:
                line_start = float(line["start"])
                line_end = line_start + float(line["duration"])
                if clip_contains_transcript(clip_start, clip_end, line_start, line_end):
                    short_transcripts.append({
                        "text": line["text"],
                        "start": line_start,
                        "duration": line["duration"]
                    })
        shorts_transcripts.append(short_transcripts)
        print(short_transcripts)

    # -------------------------
    # Save updated shorts plan
    # -------------------------

    output_file = "shorts_transcription.json"
    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(shorts_transcripts, f, indent=4, ensure_ascii=False)

    print(f"\nMerged transcripts saved to {output_file}")
