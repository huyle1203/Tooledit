from googletrans import Translator
import srt
from datetime import timedelta

translator = Translator()

def translate_subtitles(input_path: str, output_path: str):
    with open(input_path, 'r', encoding='utf-8') as f:
        subtitles = srt.parse(f.read())

    translated_subtitles = []
    for sub in subtitles:
        translated_text = translator.translate(sub.content, src='zh-cn', dest='vi').text
        translated_subtitles.append(srt.Subtitle(
            index=sub.index,
            start=sub.start,
            end=sub.end,
            content=translated_text
        ))

    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(srt.compose(translated_subtitles))
