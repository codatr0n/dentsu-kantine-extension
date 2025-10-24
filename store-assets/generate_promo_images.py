#!/usr/bin/env python3
"""
Generate promotional images for Chrome Web Store listing.
Run with: python3 generate_promo_images.py
"""

try:
    from PIL import Image, ImageDraw, ImageFont
except ImportError:
    print("PIL/Pillow not found. Install with: pip3 install Pillow")
    exit(1)

def draw_utensils(draw, center_x, center_y, scale=1.0):
    """Draw fork and spoon icon."""
    # Fork (left side)
    fork_x = int(center_x - (26 * scale))
    fork_width = max(2, int(4 * scale))
    fork_height = int(50 * scale)
    fork_y = int(center_y - (5 * scale))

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

    # Spoon (right side)
    spoon_x = int(center_x + (22 * scale))
    spoon_y = fork_y

    # Spoon handle
    draw.rectangle(
        [spoon_x, spoon_y, spoon_x + fork_width, spoon_y + fork_height],
        fill='white'
    )

    # Spoon bowl (ellipse)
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

def create_gradient(width, height, start_color, end_color):
    """Create a gradient background."""
    base = Image.new('RGB', (width, height), start_color)
    top = Image.new('RGB', (width, height), end_color)
    mask = Image.new('L', (width, height))
    mask_data = []
    for y in range(height):
        mask_data.extend([int(255 * (y / height))] * width)
    mask.putdata(mask_data)
    base.paste(top, (0, 0), mask)
    return base

def hex_to_rgb(hex_color):
    """Convert hex color to RGB tuple."""
    hex_color = hex_color.lstrip('#')
    return tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))

def create_small_promo_tile():
    """Create 440x280 small promotional tile."""
    width, height = 440, 280

    # Create gradient background
    img = create_gradient(width, height, hex_to_rgb('#667eea'), hex_to_rgb('#764ba2'))
    draw = ImageDraw.Draw(img)

    # Draw icon (centered left)
    icon_center_x = 100
    icon_center_y = height // 2
    draw_utensils(draw, icon_center_x, icon_center_y, scale=1.5)

    # Add text
    try:
        # Try to use a nice font
        font_large = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 36)
        font_small = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 18)
    except:
        # Fallback to default font
        font_large = ImageFont.load_default()
        font_small = ImageFont.load_default()

    # Title
    title = "Dentsu Kantine Menu"
    title_x = 180
    title_y = height // 2 - 30
    draw.text((title_x, title_y), title, fill='white', font=font_large)

    # Subtitle
    subtitle = "Quick view of today's lunch menu"
    subtitle_x = 180
    subtitle_y = height // 2 + 10
    draw.text((subtitle_x, subtitle_y), subtitle, fill='white', font=font_small)

    return img

def create_marquee_tile():
    """Create 1400x560 marquee promotional tile."""
    width, height = 1400, 560

    # Create gradient background
    img = create_gradient(width, height, hex_to_rgb('#667eea'), hex_to_rgb('#764ba2'))
    draw = ImageDraw.Draw(img)

    # Draw large icon (centered left)
    icon_center_x = 250
    icon_center_y = height // 2
    draw_utensils(draw, icon_center_x, icon_center_y, scale=3.0)

    # Add text
    try:
        # Try to use a nice font
        font_title = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 72)
        font_subtitle = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 32)
        font_features = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 24)
    except:
        # Fallback to default font
        font_title = ImageFont.load_default()
        font_subtitle = ImageFont.load_default()
        font_features = ImageFont.load_default()

    # Title
    title = "Dentsu Kantine Menu"
    title_x = 480
    title_y = height // 2 - 100
    draw.text((title_x, title_y), title, fill='white', font=font_title)

    # Subtitle
    subtitle = "Quick view of today's lunch menu"
    subtitle_x = 480
    subtitle_y = height // 2 - 10
    draw.text((subtitle_x, subtitle_y), subtitle, fill='white', font=font_subtitle)

    # Features
    features = [
        "🍽️  Daily menu at a glance",
        "⚡  Fast and lightweight",
        "🎨  Clean, minimal interface"
    ]

    feature_x = 480
    feature_y = height // 2 + 50
    for feature in features:
        draw.text((feature_x, feature_y), feature, fill='white', font=font_features)
        feature_y += 35

    return img

# Generate promotional images
print("Generating promotional images...")

print("Creating small promo tile (440x280)...")
small_tile = create_small_promo_tile()
small_tile.save('promo-images/small-promo-tile-440x280.png')
print("  ✓ promo-images/small-promo-tile-440x280.png created")

print("Creating marquee tile (1400x560)...")
marquee_tile = create_marquee_tile()
marquee_tile.save('promo-images/marquee-tile-1400x560.png')
print("  ✓ promo-images/marquee-tile-1400x560.png created")

print("\nAll promotional images generated successfully!")
print("\nNext steps:")
print("1. Add your screenshot(s) to store-assets/screenshots/")
print("2. Review the generated promotional images")
print("3. Edit if needed to match your branding")
