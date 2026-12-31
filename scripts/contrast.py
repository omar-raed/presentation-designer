#!/usr/bin/env python3
"""WCAG contrast ratio: contrast.py FOREGROUND BACKGROUND (hex)."""
import sys


def luminance(hex_color):
    h = hex_color.lstrip("#")
    if len(h) != 6:
        raise ValueError(f"expected 6 hex digits, got {hex_color!r}")
    c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    c = [x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]


def ratio(a, b):
    hi, lo = sorted((luminance(a), luminance(b)), reverse=True)
    return (hi + 0.05) / (lo + 0.05)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    r = ratio(sys.argv[1], sys.argv[2])
    print(f"{r:.2f}:1  normal text: {'pass' if r >= 4.5 else 'FAIL'}  "
          f"large text: {'pass' if r >= 3 else 'FAIL'}")
