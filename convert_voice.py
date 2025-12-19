from pydub import AudioSegment
from pydub.utils import which
import os

# 🔴 FORCE FFmpeg PATH (CHANGE THIS)
FFMPEG_PATH = r"C:\ffmpeg-8.0.1-essentials_build\bin\ffmpeg.exe"

AudioSegment.converter = FFMPEG_PATH
AudioSegment.ffmpeg = FFMPEG_PATH
AudioSegment.ffprobe = FFMPEG_PATH

print("Using FFmpeg at:", FFMPEG_PATH)

audio = AudioSegment.from_file("reference.m4a", format="m4a")

audio = audio.set_channels(1)
audio = audio.set_frame_rate(16000)

audio.export("reference.wav", format="wav")

print("✅ Converted to reference.wav")

