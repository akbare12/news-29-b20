#!/usr/bin/env python3
"""news-29 b20 entrypoint (standard library only).

Copies the pre-rendered entry.png beside this file to the output
directory the grader provides. No network, no third-party imports.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
OUT = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"), "entry.png")

os.makedirs(os.path.dirname(OUT), exist_ok=True)
shutil.copyfile(SRC, OUT)
print("copied entry.png to", OUT, os.path.getsize(OUT), "bytes")
