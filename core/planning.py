import os
from modules.ai_planner import plan_clips_and_shorts


def list_transcripts(workspace):
    transcripts = []

    for file in os.listdir(workspace):
        if file.startswith("transcript_") and file.endswith(".json"):
            transcripts.append(file)

    return transcripts


def planning_flow(workspace):

    print("\n[AI Planning Mode]")

    transcripts = list_transcripts(workspace)

    if not transcripts:
        print("No transcript JSON files found in workspace.")
        return

    print("\nAvailable transcripts:\n")

    for i, file in enumerate(transcripts, start=1):
        print(f"{i}. {file}")

    while True:
        try:
            choice = int(input("\nSelect transcript number: "))
            if 1 <= choice <= len(transcripts):
                selected_file = transcripts[choice - 1]
                break
        except:
            pass

        print("Invalid selection. Try again.")

    # Extract video_id from filename
    # transcript_xxxxx.json → xxxxx
    video_id = selected_file.replace("transcript_", "").replace(".json", "")

    print(f"\nSelected transcript: {selected_file}")

    success = plan_clips_and_shorts(workspace, video_id)

    if success:
        print("\nPlanning phase completed.")
    else:
        print("Planning failed.")
