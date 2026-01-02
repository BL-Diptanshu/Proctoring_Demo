from fastapi import APIRouter
from fastapi.responses import StreamingResponse
from app.services.camera_service import generate_frames

router = APIRouter()

@router.get("/video")
def video_feed():
    return StreamingResponse(
        generate_frames(),
        media_type="multipart/x-mixed-replace; boundary=frame"
    )
