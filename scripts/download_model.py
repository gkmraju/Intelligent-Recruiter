#!/usr/bin/env python3
"""One-time precompute step: download the local embedding model.

Install the optional ML dependencies, then run this ONCE with internet access:

    pip install -r requirements-ml.txt
    python scripts/download_model.py

It saves sentence-transformers/all-MiniLM-L6-v2 (~80 MB) to ./models/.
The ranking step then loads it from disk with ZERO network calls, keeping the
export path offline and CPU friendly.
"""
from __future__ import annotations

from pathlib import Path

from sentence_transformers import SentenceTransformer

TARGET = Path(__file__).resolve().parents[1] / "models" / "all-MiniLM-L6-v2"

if __name__ == "__main__":
    print("Downloading sentence-transformers/all-MiniLM-L6-v2 ...")
    model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    model.save(str(TARGET))
    print(f"Saved to {TARGET}")
