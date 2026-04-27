import os
import json

def save_trim_txt(workspace, clips):
    path = os.path.join(workspace, "trim.txt")

    with open(path, "w", encoding="utf-8") as f:
        for clip in clips:
            f.write(f"{clip['start']} {clip['end']}\n")

    return path

def generate_trim(workspace):
    plan_path = os.path.join(workspace, "shorts_plan.json")

    if not os.path.exists(plan_path):
        print("shorts_plan.json not found.")
        return


    with open(plan_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    clips = data.get("clips", [])
    
    save_trim_txt(workspace, clips)
    print("trim.txt is successfully generated!")

    if not clips:
        print("No clips found.")
        return
    
    