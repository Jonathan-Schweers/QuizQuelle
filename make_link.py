#!/usr/bin/env python3
"""Erzeugt aus einer Quiz-JSON einen Host-Link.
Aufruf: python3 make_link.py quiz.json https://jonathan-schweers.github.io/QuizQuelle/"""
import base64, json, sys, zlib
quiz = json.load(open(sys.argv[1], encoding="utf-8"))
base = sys.argv[2] if len(sys.argv) > 2 else "https://jonathan-schweers.github.io/QuizQuelle/"
c = zlib.compressobj(9, zlib.DEFLATED, -15)  # raw deflate, wie CompressionStream('deflate-raw')
data = c.compress(json.dumps(quiz, ensure_ascii=False, separators=(",", ":")).encode()) + c.flush()
print(base + "#quiz=" + base64.urlsafe_b64encode(data).decode().rstrip("="))
