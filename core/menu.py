from core.research import research_flow
from core.execute import execute_flow
from core.planning import planning_flow
from core.download import download_flow
from core.clips import create_clips
from core.generate_trim import generate_trim
from core.generate_transcript import generate_transcript

def show_menu(workspace):
    while True:
        print("\n============================")
        print("      YT TO SHORTS TOOL")
        print("============================")
        print(f"Workspace: {workspace}")
        print("\n1. Download")
        print("2. Transcribe")
        print("3. AI Planning")
        print("4. Generate trim.txt")
        print("5. Generate transcription")
        print("0. Exit")

        choice = input("\nSelect option: ")

        if choice == "1":
            download_flow(workspace)
        if choice == "2":
            research_flow(workspace)
        if choice == "3":
            planning_flow(workspace)
        elif choice == "4":
            generate_trim(workspace)
        elif choice == "5":
            generate_transcript(workspace)
        elif choice == "0":
            print("Exiting...")
            break
        else:
            print("Invalid option.")
