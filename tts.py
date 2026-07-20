import requests
import os

def generate_vietnamese_voiceover(subtitle_path: str, output_path: str):
    # Đọc phụ đề
    with open(subtitle_path, 'r', encoding='utf-8') as f:
        text = " ".join([line.strip() for line in f if not line.isdigit() and '-->' not in line])

    # API FPT AI TTS (thay bằng API thật)
    headers = {
        "Authorization": f"Bearer {os.getenv('FPT_AI_API_KEY')}",
        "Content-Type": "application/json"
    }
    data = {
        "text": text,
        "voice": "vi-VN-Female",  # Giọng nữ Việt
        "speed": 1.0
    }

    response = requests.post(
        "https://api.fpt.ai/tts/v1/voice",
        headers=headers,
        json=data
    )

    if response.status_code == 200:
        with open(output_path, 'wb') as f:
            f.write(response.content)
        return True
    else:
        raise Exception(f"Lỗi API FPT AI: {response.text}")
