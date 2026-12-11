#!/usr/bin/env python3
"""
Token-to-hour FinOps TCO calculator comparing Gemini Transcribe 1 & Live 1
against Deepgram Nova-3, ElevenLabs Scribe, and OpenAI GPT Transcribe.
"""
from __future__ import annotations

# Measured audio tokenization rate on Gemini Transcribe 1 (~25-32 audio tokens/sec;
# 90,000-115,200 audio tokens/hr + ~12,000 output text tokens/hr for normal speech).
AUDIO_TOKENS_PER_HOUR = 90_000
TEXT_TOKENS_PER_HOUR = 12_000


def gemini_batch_hourly_usd(
    audio_tok_hr: int = AUDIO_TOKENS_PER_HOUR,
    text_tok_hr: int = TEXT_TOKENS_PER_HOUR,
) -> float:
    # Paid tier: $1.25 / 1M audio input tokens + $7.50 / 1M text output tokens
    return (audio_tok_hr / 1_000_000) * 1.25 + (text_tok_hr / 1_000_000) * 7.50


def gemini_live_hourly_usd(
    audio_tok_hr: int = AUDIO_TOKENS_PER_HOUR,
    text_tok_hr: int = TEXT_TOKENS_PER_HOUR,
) -> float:
    # Paid tier: $2.50 / 1M audio input tokens + $15.00 / 1M text output tokens
    return (audio_tok_hr / 1_000_000) * 2.50 + (text_tok_hr / 1_000_000) * 15.00


PROVIDERS_PER_HOUR = {
    "Gemini Transcribe 1 (Batch)": round(gemini_batch_hourly_usd(), 4),
    "ElevenLabs Scribe (Batch)": 0.2200,
    "Deepgram Nova-3 (Batch PAYG)": 0.2580,
    "OpenAI GPT Transcribe (Batch)": 0.3600,
    "Gemini Transcribe Live 1 (Stream)": round(gemini_live_hourly_usd(), 4),
    "ElevenLabs Scribe Live (Stream)": 0.3900,
    "Deepgram Nova-3 (Stream PAYG)": 0.2880,
    "OpenAI Live Transcribe (Stream)": 1.0200,
}


def main() -> None:
    volumes = [100, 1_000, 10_000]
    header = f"{'Provider / Endpoint':<36} | {'$/hr':>7} | " + " | ".join(
        f"{v:>7} hrs" for v in volumes
    )
    print(header)
    print("-" * len(header))
    for name, rate in PROVIDERS_PER_HOUR.items():
        cols = " | ".join(f"${rate * v:>9,.2f}" for v in volumes)
        print(f"{name:<36} | ${rate:>6.3f} | {cols}")


if __name__ == "__main__":
    main()
