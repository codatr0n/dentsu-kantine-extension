#!/usr/bin/env python3
"""
Simple script to generate placeholder icons for the Chrome extension.
Run with: python3 generate_icons.py
"""

try:
    from PIL import Image, ImageDraw
except ImportError:
    print("PIL/Pillow not found. Install with: pip3 install Pillow")
    exit(1)

def create_icon(size):
    """Create a simple icon with a fork and spoon design."""
    # Create image with purple background
    img = Image.new('RGB', (size, size), color='#667eea')
    draw = ImageDraw.Draw(img)

    # Scale factor
    scale = size / 128
    center = size // 2

    # Draw fork (left side)
    fork_x = int(center - (26 * scale))
    fork_width = max(1, int(4 * scale))
    fork_height = int(50 * scale)
    fork_y = int(center - (5 * scale))

    # Fork handle
    draw.rectangle(
        [fork_x, fork_y, fork_x + fork_width, fork_y + fork_height],
        fill='white'
    )

    # Fork prongs
    for i in [-1, 0, 1]:
        prong_x = int(fork_x + (i * 6 * scale))
        prong_y = int(fork_y - (18 * scale))
        draw.rectangle(
            [prong_x, prong_y, prong_x + fork_width, fork_y],
            fill='white'
        )

    # Draw spoon (right side)
    spoon_x = int(center + (22 * scale))
    spoon_y = fork_y

    # Spoon handle
    draw.rectangle(
        [spoon_x, spoon_y, spoon_x + fork_width, spoon_y + fork_height],
        fill='white'
    )

    # Spoon bowl (ellipse approximated as circle)
    bowl_radius = int(8 * scale)
    bowl_center_x = spoon_x + fork_width // 2
    bowl_center_y = int(spoon_y - (10 * scale))
    draw.ellipse(
        [
            bowl_center_x - bowl_radius,
            bowl_center_y - int(10 * scale),
            bowl_center_x + bowl_radius,
            bowl_center_y + int(10 * scale)
        ],
        fill='white'
    )

    return img

# Generate icons at different sizes
sizes = [16, 48, 128]

for size in sizes:
    print(f"Generating icon{size}.png...")
    icon = create_icon(size)
    icon.save(f'icon{size}.png')
    print(f"  ✓ icon{size}.png created")

print("\nAll icons generated successfully!")
