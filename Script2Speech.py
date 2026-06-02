import argparse
from gtts import gTTS

parser = argparse.ArgumentParser(description="텍스트 파일을 음성(mp3)으로 변환합니다.")
parser.add_argument("input", help="입력 텍스트 파일 경로")
parser.add_argument("output", help="출력 mp3 파일 경로")
args = parser.parse_args()

with open(args.input, "r", encoding="utf-8") as file:
    text = file.read()

tts = gTTS(text=text, lang='en', slow=False)
tts.save(args.output)
