# Gemini Transcribe 1 & Live 1 Benchmark Suite

Reproducible verification scripts and token-to-hour FinOps calculator accompanying the engineering deep dive on [alekseialeinikov.com](https://www.alekseialeinikov.com/en/blog/topics/ai/gemini-transcribe-1-vs-whisper-deepgram-nova-3-scribe-api-benchmark).

## What This Repository Verifies

1. **`benchmark_transcribe.py`** — Calls `models/gemini-transcribe-1` over the Gemini Interactions API (`v1beta/interactions`) on any local audio sample to compare:
   - `verbatim` mode with speaker diarization (`diarization_mode="speaker"`) and word-level timestamps (`timestamp_granularities=["word"]`).
   - `smart` mode (inline spoken self-correction and disfluency cleanup) combined with `custom_vocabulary` domain biasing.
2. **`finops_matrix.py`** — Computes exact hourly and monthly Speech-to-Text TCO (`100` to `10,000` audio hours) from measured audio/text token consumption (`$1.25 / $7.50` per `1M` tokens on `gemini-transcribe-1` and `$2.50 / $15.00` per `1M` tokens on `gemini-transcribe-live-1`) versus Deepgram Nova-3, ElevenLabs Scribe, and OpenAI GPT Transcribe.

## Quick Start

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

# Run FinOps cost matrix (no API key required)
python3 finops_matrix.py

# Run live API verification against your own WAV/MP3 file
export GEMINI_API_KEY="your-gemini-api-key"
python3 benchmark_transcribe.py sample.wav
```
