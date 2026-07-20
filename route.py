from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session
from typing import Optional
import os
import subprocess
from datetime import datetime

from ....crud import job as job_crud
from ....models import schemas, models
from ....database import SessionLocal
from ....lib import bilibili, subtitle, tts, video

router = APIRouter()

@router.post("/")
async def translate_video(
    request: schemas.TranslationRequest,
    db: Session = Depends(SessionLocal),
    token: str = Depends(get_current_user)
):
    # Kiểm tra số dư
    user = db.query(models.User).filter(models.User.id == token.user_id).first()
    if not user or user.balance < 500:
        raise HTTPException(status_code=402, detail="Số dư không đủ")

    # Tạo job
    job_id = str(uuid.uuid4())
    job = models.TranslationJob(
        id=job_id,
        user_id=user.id,
        bilibili_url=request.bilibili_url,
        status="processing",
        created_at=datetime.utcnow()
    )
    db.add(job)
    db.commit()

    try:
        # 1. Tải video từ Bilibili
        video_path = f"./videos/{job_id}.mp4"
        bilibili.download_video(request.bilibili_url, video_path)

        # 2. Trích xuất phụ đề tiếng Trung
        transcript_zh = f"./subtitles/{job_id}_zh.srt"
        subtitle.extract_subtitles(video_path, transcript_zh)

        # 3. Dịch phụ đề sang tiếng Việt
        transcript_vi = f"./subtitles/{job_id}_vi.srt"
        subtitle.translate_subtitles(transcript_zh, transcript_vi)

        # 4. Chèn phụ đề vào video
        temp_subbed = f"./videos/{job_id}_subbed.mp4"
        video.apply_hardsub(video_path, transcript_vi, temp_subbed)

        # 5. Tạo giọng đọc AI (FPT AI)
        voice_audio = f"./audio/{job_id}_voice.mp3"
        tts.generate_vietnamese_voiceover(transcript_vi, voice_audio)

        # 6. Ghép giọng vào video
        output_path = f"./videos/{job_id}_translated.mp4"
        video.merge_audio_video(temp_subbed, voice_audio, output_path)

        # 7. Cập nhật job và trừ tiền
        job.status = "completed"
        job.video_url = f"https://your-vercel-frontend.vercel.app/api/translation/download/{job_id}"
        user.balance -= 500
        db.commit()

        return JSONResponse({
            "video_url": job.video_url,
            "message": "Dịch phim thành công"
        })

    except Exception as e:
        job.status = "failed"
        db.commit()
        raise HTTPException(status_code=500, detail=f"Lỗi dịch phim: {str(e)}")

@router.get("/download/{job_id}")
async def download_video(job_id: str, db: Session = Depends(SessionLocal)):
    job = db.query(models.TranslationJob).filter(models.TranslationJob.id == job_id).first()
    if not job or job.status != "completed":
        raise HTTPException(status_code=404, detail="Job không tồn tại hoặc chưa hoàn thành")

    return JSONResponse({
        "video_url": f"https://your-vercel-frontend.vercel.app/api/translation/download/{job_id}"
    })
