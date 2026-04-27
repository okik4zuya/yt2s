from modules.transcribe import transcribe_video


def research_flow(workspace, language_code="en", log=print):
    video_id = transcribe_video(workspace, language_code=language_code, log=log)
    if video_id:
        log("[Transcribe] Completed.")
    else:
        log("[Transcribe] Failed.")
    return video_id


def research_flow_ids(workspace, video_ids: list[str], language_code="en", log=print):
    success, failed = 0, 0
    for vid in video_ids:
        result = transcribe_video(workspace, language_code=language_code, video_id=vid, log=log)
        if result:
            success += 1
        else:
            failed += 1
    log(f"[Transcribe] Done — {success} succeeded, {failed} failed.")
