#!/usr/bin/env python3
"""Transcribe MP4 files using OpenAI Whisper (local) or the OpenAI API."""

import argparse
import os
import subprocess
import sys
import tempfile

def _ffmpeg_bin() -> str:
    try:
        result = subprocess.run(["ffmpeg", "-version"], capture_output=True)
        if result.returncode == 0:
            return "ffmpeg"
    except FileNotFoundError:
        pass
    try:
        import imageio_ffmpeg
        return imageio_ffmpeg.get_ffmpeg_exe()
    except ImportError:
        pass
    raise RuntimeError("ffmpeg nicht gefunden. Bitte installieren: apt install ffmpeg  oder  pip install imageio[ffmpeg]")


def extract_audio(mp4_path: str, wav_path: str) -> None:
    result = subprocess.run(
        [_ffmpeg_bin(), "-y", "-i", mp4_path, "-ar", "16000", "-ac", "1", "-c:a", "pcm_s16le", wav_path],
        capture_output=True,
    )
    if result.returncode != 0:
        raise RuntimeError(f"ffmpeg failed:\n{result.stderr.decode()}")


def transcribe_local(wav_path: str, model_name: str, language: str | None) -> str:
    import whisper
    model = whisper.load_model(model_name)
    options = {}
    if language:
        options["language"] = language
    result = model.transcribe(wav_path, **options)
    return result["text"]


def transcribe_api(wav_path: str, language: str | None) -> str:
    from openai import OpenAI
    client = OpenAI()
    with open(wav_path, "rb") as f:
        kwargs = {"model": "whisper-1", "file": f}
        if language:
            kwargs["language"] = language
        response = client.audio.transcriptions.create(**kwargs)
    return response.text


def process(mp4_path: str, args: argparse.Namespace) -> None:
    if not os.path.isfile(mp4_path):
        print(f"[error] file not found: {mp4_path}", file=sys.stderr)
        return

    out_path = os.path.splitext(mp4_path)[0] + ".txt"
    print(f"Transkribiere: {mp4_path}")

    with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as tmp:
        wav_path = tmp.name

    try:
        extract_audio(mp4_path, wav_path)

        if args.api:
            text = transcribe_api(wav_path, args.language)
        else:
            text = transcribe_local(wav_path, args.model, args.language)
    finally:
        os.unlink(wav_path)

    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text.strip() + "\n")

    print(f"  -> gespeichert: {out_path}")


def main() -> None:
    parser = argparse.ArgumentParser(
        description="MP4-Transkription mit Whisper",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Beispiele:
  python transcribe.py video.mp4
  python transcribe.py *.mp4 --language de
  python transcribe.py video.mp4 --model large
  python transcribe.py video.mp4 --api          # OpenAI-API (OPENAI_API_KEY erforderlich)
""",
    )
    parser.add_argument("files", nargs="+", metavar="FILE", help="MP4-Datei(en)")
    parser.add_argument(
        "--model",
        default="base",
        choices=["tiny", "base", "small", "medium", "large"],
        help="Whisper-Modell (Standard: base)",
    )
    parser.add_argument("--language", help="Sprache, z.B. 'de', 'en' (auto-detect wenn nicht angegeben)")
    parser.add_argument("--api", action="store_true", help="OpenAI-API statt lokalem Whisper verwenden")
    args = parser.parse_args()

    for f in args.files:
        process(f, args)


if __name__ == "__main__":
    main()
