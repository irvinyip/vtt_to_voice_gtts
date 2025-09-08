import webvtt
from gtts import gTTS
from pydub import AudioSegment, silence
from pydub.generators import WhiteNoise
import os
import tempfile
import re
import argparse

AudioSegment.converter = "C:\\ffmpeg\\bin\\ffmpeg.exe"
AudioSegment.ffprobe = "C:\\ffmpeg\\bin\\ffprobe.exe"

def clean_text(text):
    """Clean and normalize text from VTT captions"""
    # Remove VTT markup tags
    text = re.sub(r'<[^>]+>', '', text)
    # Remove multiple spaces
    text = re.sub(r'\s+', ' ', text)
    # Remove leading/trailing spaces
    return text.strip()

def text_to_speech(text, output_file, lang='en'):
    """Convert text to speech using gTTS"""
    if text:
        tts = gTTS(text=text, lang=lang, slow=False)
        tts.save(output_file)

def create_silence(duration_ms):
    """Generate a silent audio segment of specified duration"""
    return AudioSegment.silent(duration=duration_ms)

def vtt_to_audio(vtt_file_path, output_audio_path, lang='en', min_silence_len=100, playback_speed=1.2):
    """
    Convert VTT file to audio with proper timing and pauses.
    If an audio segment is longer than its VTT block, it will delay subsequent segments.
    If it's shorter, it will be padded with silence to match the VTT block's end time.
    
    Args:
        vtt_file_path: Path to the input VTT file
        output_audio_path: Path to save the output audio file
        lang: Language code for TTS (default: 'en')
        min_silence_len: Minimum silence length between segments in ms (default: 100)
        playback_speed: The playback speed of the audio (default: 1.2)
    """
    with tempfile.TemporaryDirectory() as temp_dir:
        final_audio = AudioSegment.empty()
        captions = list(webvtt.read(vtt_file_path))

        for i, caption in enumerate(captions):
            text = clean_text(caption.text)
            if not text:
                continue

            temp_audio_path = os.path.join(temp_dir, f"segment_{i}.mp3")
            text_to_speech(text, temp_audio_path, lang)
            audio_segment = AudioSegment.from_mp3(temp_audio_path)
            if playback_speed != 1.0:
                audio_segment = audio_segment.speedup(playback_speed=playback_speed)

            # Calculate silence needed to align with the VTT start time
            target_start_time_ms = caption.start_in_seconds * 1000
            current_duration_ms = len(final_audio)
            
            silence_needed_ms = target_start_time_ms - current_duration_ms
            if silence_needed_ms > 0:
                final_audio += create_silence(silence_needed_ms)
            
            # Add the generated audio
            final_audio += audio_segment

            # If the audio is shorter than its intended block, pad with silence
            # to ensure the next segment doesn't start before the VTT end time.
            intended_end_time_ms = caption.end_in_seconds * 1000
            actual_end_time_ms = len(final_audio)
            if actual_end_time_ms < intended_end_time_ms:
                padding_silence = intended_end_time_ms - actual_end_time_ms
                final_audio += create_silence(padding_silence)

        if len(final_audio) > 0:
            final_audio.export(output_audio_path, format="mp3")
            print(f"Audio successfully generated and saved to: {output_audio_path}")
        else:
            print("No audio segments were generated.")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Convert a VTT subtitle file to an audio file.")
    parser.add_argument("input_vtt", help="The path to the input VTT file.")
    parser.add_argument("output_audio", help="The path to the output audio file.")
    parser.add_argument("--lang", default="en", help="The language for the text-to-speech conversion (e.g., 'en', 'ja', 'zh-CN').")
    parser.add_argument("--playback_speed", type=float, default=1.2, help="The playback speed of the audio (e.g., 1.0, 1.5, 2.0).")
    
    args = parser.parse_args()
    
    vtt_to_audio(args.input_vtt, args.output_audio, lang=args.lang, playback_speed=args.playback_speed)