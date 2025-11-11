import os
import allure

def capture_failure_artifacts(page, request, failed):
    """Capture screenshot on failure and attach to Allure."""
    if failed:
        try:
            png_bytes = page.screenshot(full_page=True)
            allure.attach(
                png_bytes,
                name=f"{request.node.name}.png",
                attachment_type=allure.attachment_type.PNG,
            )
            print(f"[Allure] Screenshot attached for {request.node.name}")
        except Exception as e:
            print(f"[Warning] Screenshot failed: {e}")


def manage_videos(page, context, failed):
    """Retain or delete videos based on test result."""
    try:
        video_path = page.video.path() if page.video else None
        context.close()
        if not failed and video_path and os.path.exists(video_path):
            os.remove(video_path)
        elif failed and video_path:
            print(f"[Video] Retained failed test video: {video_path}")
    except Exception as e:
        print(f"[Warning] Video handling error: {e}")
