#!/usr/bin/env python3
"""Эталонное решение дня 2: просто base64."""
import base64

raw = "Y3liZXJ7YjY0X2lzX25vdF9lbmNyeXB0aW9uX30="
print(base64.b64decode(raw).decode())
