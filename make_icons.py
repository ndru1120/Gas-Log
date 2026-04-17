#!/usr/bin/env python3
"""Generate PWA icons for Fuel Log app"""

try:
    from PIL import Image, ImageDraw, ImageFont
except ImportError:
    import subprocess
    subprocess.run(['pip', 'install', 'Pillow', '--break-system-packages', '-q'])
    from PIL import Image, ImageDraw, ImageFont

import os

os.makedirs('icons', exist_ok=True)

def make_icon(size):
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    # Background rounded rect
    margin = size // 10
    r = size // 5
    draw.rounded_rectangle([margin, margin, size - margin, size - margin],
                            radius=r, fill='#0a0a0a')

    # Gold circle
    cx, cy = size // 2, size // 2
    cr = size // 3
    draw.ellipse([cx - cr, cy - cr, cx + cr, cy + cr], fill='#c8a96e')

    # Fuel pump emoji approximation - simple ⛽ shape
    # Inner dark circle
    ir = cr - size // 12
    draw.ellipse([cx - ir, cy - ir, cx + ir, cy + ir], fill='#0a0a0a')

    # Letter F
    fs = size // 4
    fx, fy = cx - fs // 3, cy - fs // 2
    draw.rectangle([fx, fy, fx + fs // 4, fy + fs], fill='#c8a96e')
    draw.rectangle([fx, fy, fx + fs * 2 // 3, fy + fs // 5], fill='#c8a96e')
    draw.rectangle([fx, fy + fs * 2 // 5, fx + fs // 2, fy + fs // 2], fill='#c8a96e')

    return img

for size in [192, 512]:
    icon = make_icon(size)
    icon.save(f'icons/icon-{size}.png', 'PNG')
    print(f'Created icons/icon-{size}.png')

print('Icons created successfully!')
