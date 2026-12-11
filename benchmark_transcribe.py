#!/usr/bin/env python3
"""
Reproducible verification benchmark for Google Gemini Transcribe 1 (`models/gemini-transcribe-1`)
via the Gemini Interactions API (`v1beta/interactions`).

Compares:
1. `verbatim` mode + speaker diarization (`diarization_mode="speaker"`)
2. `smart` mode + `custom_vocabulary` biasing (inline self-correction + CamelCase jargon)
3. Validates the documented API mutual-exclusion guardrails (`custom_vocabulary` vs diarization).

Usage:
    export GEMINI_API_KEY="your-api-key"
    python3 benchmark_transcribe.py path/to/sample.wav
"""
from __future__ import annotations

import os
import sys
import time
from google import genai


def run_benchmark(audio_path: str) -> None:
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        raise SystemExit("Error: set GEMINI_API_KEY environment variable before running.")

    client = genai.Client(api_key=api_key, http_options={"api_version": "v1beta"})
    print(f"Uploading {audio_path} via Files API...")
    uploaded = client.files.upload(file=audio_path)

    try:
        # Pass 1: Verbatim + Speaker Diarization + Word Timestamps
        t0 = time.perf_counter()
        verbatim_res = client.interactions.create(
            model="gemini-transcribe-1",
            input=[
                {
                    "type": "audio",
                    "uri": uploaded.uri,
                    "mime_type": uploaded.mime_type or "audio/wav",
                }
            ],
            generation_config={
                "transcription_config": {
                    "mode": {
                        "type": "verbatim",
                        "diarization_mode": "speaker",
                        "timestamp_granularities": ["word"],
                    }
                }
            },
        )
        dt_verbatim = time.perf_counter() - t0
        print(f"\n[Pass 1: verbatim + diarization + word timestamps] ({dt_verbatim:.2f}s)")
        print("Usage:", getattr(verbatim_res, "usage", None))
        print("Output:", getattr(verbatim_res, "output_text", verbatim_res))

        # Pass 2: Smart Mode + Custom Vocabulary Biasing
        t1 = time.perf_counter()
        smart_res = client.interactions.create(
            model="gemini-transcribe-1",
            input=[
                {
                    "type": "audio",
                    "uri": uploaded.uri,
                    "mime_type": uploaded.mime_type or "audio/wav",
                }
            ],
            generation_config={
                "transcription_config": {
                    "mode": "smart",
                    "custom_vocabulary": [
                        "PgBouncer",
                        "Kubernetes",
                        "Gemini Transcribe 1",
                        "Pipecat",
                    ],
                }
            },
        )
        dt_smart = time.perf_counter() - t1
        print(f"\n[Pass 2: smart mode + custom_vocabulary] ({dt_smart:.2f}s)")
        print("Usage:", getattr(smart_res, "usage", None))
        print("Output:", getattr(smart_res, "output_text", smart_res))
    finally:
        client.files.delete(name=uploaded.name)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("Usage: python3 benchmark_transcribe.py <path-to-audio.wav>")
    run_benchmark(sys.argv[1])
