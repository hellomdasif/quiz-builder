#!/usr/bin/env python3
"""
KBC-Style Quiz Generator - Simplified Template Version
Generates quiz images using professional template
Supports command-line arguments for full customization
"""

from PIL import Image, ImageDraw, ImageFont
import random
import os
import argparse
import json

# ============================================================
# CONFIGURATION - ADJUST THESE VALUES
# ============================================================

# Paths
TEMPLATE_PATH = "template.png"
BG_IMAGE_PATH = ""         # Background image for number area (leave empty to not use)
OUTPUT_PATH = "kbc_quiz_final.png"
FONT_PATH = "/Users/asif/Downloads/DejaVu_Sans/DejaVuSans-Bold.ttf"
HINDI_FONT_PATH = "Noto_Sans_Devanagari/static/NotoSansDevanagari-Bold.ttf"  # Hindi/Devanagari font
EMOJI_FONT_PATH = "Noto_Color_Emoji/NotoColorEmoji-Regular.ttf"  # Emoji support
AUTO_DETECT_LANGUAGE = True  # Automatically detect and use appropriate font for Hindi text

# Full background settings
USE_FULL_BACKGROUND = True       # Use custom background for entire image
FULL_BG_PATH = "background.jpg"  # Path to full background image
FULL_BG_OPACITY = 255            # Opacity of full background (0-255, 255 = fully opaque)
FULL_BG_BLUR = 3                 # Blur amount for background (0 = no blur, 3-5 = professional subtle blur)
REMOVE_BLACK_FROM_TEMPLATE = True  # Remove black color from template (makes template transparent where black exists)
BLACK_THRESHOLD = 30             # Threshold for black removal (0-50, lower = only pure black, higher = darker grays too)

# Fallback background color (used if background image not found or USE_FULL_BACKGROUND = False
USE_SOLID_BACKGROUND = False     # Use solid color instead of image
SOLID_BG_COLOR = (10, 20, 40)    # RGB color for solid background (dark blue by default)

# Professional background effects
BG_BRIGHTNESS = 0.7              # Brightness adjustment (0.5 = darker, 1.0 = original, 1.5 = brighter)
BG_CONTRAST = 1.2                # Contrast adjustment (0.5 = low contrast, 1.0 = original, 1.5 = high contrast)
BG_SATURATION = 0.8              # Color saturation (0.0 = grayscale, 1.0 = original, 1.5 = vibrant)
USE_VIGNETTE = True              # Add vignette effect (darker edges, spotlight center)
VIGNETTE_STRENGTH = 0.5          # Vignette intensity (0.0-1.0, higher = darker edges)
USE_GRADIENT_OVERLAY = True      # Add gradient overlay for depth
GRADIENT_COLOR = (0, 0, 50)      # RGB color for gradient overlay (dark blue for depth)
GRADIENT_OPACITY = 100           # Gradient overlay opacity (0-255)

# Number settings (top of image)
SHOW_NUMBER = True               # Show/hide the hidden number (set False for non-number quizzes)
NUMBER_FONT_SIZE = 160           # Font size for hidden number
NUMBER_X_POSITION = 672          # Horizontal position (672 = center of 1344px width, adjust to move left/right)
NUMBER_Y_POSITION = 10           # Vertical position of number
NUMBER_OPACITY = 18              # Opacity of number (0-255, lower = harder to see)
NUMBER_COLOR = (255, 255, 255)   # RGB color for number (white)

# Background image settings for number area
SHOW_NUMBER_BG = False           # Show/hide the number background image (set False for clean top)
USE_BG_IMAGE = False             # Use bg.png instead of dot pattern
BG_Y_POSITION = 20               # Vertical position of background from top (controls spacing from top)
BG_WIDTH = 800                   # Fixed width of background (0 = auto-fit to number width)
BG_HEIGHT = 200                  # Fixed height of background (0 = auto-fit to number height)
BG_CORNER_RADIUS = 15            # Corner radius for rounded corners (0 = no rounding)

# Number position INSIDE the background (relative to background)
NUMBER_TOP_MARGIN = 10           # Space from top of background to number
NUMBER_LEFT_MARGIN = 0           # Space from left edge (0 = centered)70# Question settings
QUESTION_FONT_SIZE = 38          # Font size for question
QUESTION_LEFT_SPACING = 360      # Question text padding from left (DO NOT CHANGE - controls where text starts)
QUESTION_MAX_WIDTH = 700         # Maximum width for question text before wrapping (adjust this for text wrapping)
QUESTION_CENTER_ALIGN = False    # True = center align multi-line text, False = left align
QUESTION_OPACITY = 255           # Opacity (0-2550
QUESTION_COLOR = (255, 255, 255) # RGB color (white)
QUESTION_SHADOW_COLOR = (0, 0, 0) # Shadow color (black)

# Option settings
OPTION_FONT_SIZE = 45            # Font size for options (will auto-reduce if text too long)
OPTION_MIN_FONT_SIZE = 28        # Minimum font size for options (don't go below this)
OPTION_MAX_WIDTH = 340           # Maximum width for option text before wrapping/reducing font
OPTION_AC_LEFT_SPACING = 200     # Options A & C padding from left edge
OPTION_BD_RIGHT_SPACING = 230    # Options B & D padding from right edge
OPTION_OPACITY = 255             # Opacity (0-255)
OPTION_COLOR = (255, 255, 255)   # RGB color (white)
OPTION_SHADOW_COLOR = (0, 0, 0)  # Shadow color (black)

# Text spacing

# Option box positions (x1, y1, x2, y2)
OPTION_A_BOX = (80, 440, 640, 550)
OPTION_B_BOX = (704, 440, 1260, 550)
OPTION_C_BOX = (80, 580, 640, 690)
OPTION_D_BOX = (704, 580, 1260, 690)

# ============================================================
# QUIZ DATA - CUSTOMIZE YOUR QUIZ HERE
# ============================================================

# Question text
QUESTION_TEXT = "CAN U TELL WHAT IS THE NUMBER?"
QUESTION_Y_CENTER = 305          # Y center position for question

# Number generation (for automatic random generation)
USE_RANDOM_NUMBER = True         # True = auto-generate random number, False = use custom data below
MIN_NUMBER = 100000
MAX_NUMBER = 999999

# Custom quiz data (used when USE_RANDOM_NUMBER = False)
CUSTOM_ANSWER = "864921"         # The correct answer (can be number or text)
CUSTOM_OPTION_A = "864921"       # Option A (can be number or text)
CUSTOM_OPTION_B = "842620"       # Option B (can be number or text)
CUSTOM_OPTION_C = "190177"       # Option C (can be number or text)
CUSTOM_OPTION_D = "817946"       # Option D (can be number or text)
# Note: One of the custom options must match CUSTOM_ANSWER

# ============================================================
# END CONFIGURATION
# ============================================================


def detect_hindi(text):
    """Detect if text contains Hindi/Devanagari characters"""
    if not text:
        return False
    # Devanagari Unicode range: U+0900 to U+097F
    for char in text:
        if '\u0900' <= char <= '\u097F':
            return True
    return False


def wrap_text(text, font, max_width):
    """
    Wrap text to fit within max_width, returns list of lines with balanced distribution.
    Respects word boundaries - never breaks words in the middle (works for Hindi and English).
    """
    # Split by spaces to preserve complete words (including Hindi words)
    words = text.split()

    # First, check if the entire text fits in one line
    full_text_bbox = font.getbbox(text)
    full_text_width = full_text_bbox[2] - full_text_bbox[0]

    if full_text_width <= max_width:
        return [text]

    lines = []
    current_line = []

    for word in words:
        # Test if adding this word exceeds max width
        test_line = ' '.join(current_line + [word])
        bbox = font.getbbox(test_line)
        text_width = bbox[2] - bbox[0]

        if text_width <= max_width:
            # Word fits, add it to current line
            current_line.append(word)
        else:
            # Word doesn't fit
            if current_line:
                # Save current line and start new line with this word
                lines.append(' '.join(current_line))
                current_line = [word]
            else:
                # Single word is too long for max_width, add it anyway (don't break the word)
                lines.append(word)
                current_line = []

    # Add the last line
    if current_line:
        lines.append(' '.join(current_line))

    return lines


def get_font_for_text(text, base_font_path, hindi_font_path, size):
    """Load appropriate font based on text content"""
    if AUTO_DETECT_LANGUAGE and detect_hindi(text):
        # Use Hindi font for Devanagari text
        try:
            return ImageFont.truetype(hindi_font_path, size)
        except Exception as e:
            print(f"Warning: Could not load Hindi font, falling back to default: {e}")
            return ImageFont.truetype(base_font_path, size)
    else:
        # Use default font for English text
        return ImageFont.truetype(base_font_path, size)


def add_rounded_corners(im, radius):
    """Add rounded corners to an image"""
    if radius == 0:
        return im

    # Create mask for rounded corners
    mask = Image.new('L', im.size, 0)
    draw = ImageDraw.Draw(mask)
    draw.rounded_rectangle([(0, 0), im.size], radius=radius, fill=255)

    # Apply mask
    im = im.convert('RGBA')
    im.putalpha(mask)
    return im


def apply_professional_effects(img):
    """Apply professional effects to background image"""
    from PIL import ImageEnhance, ImageFilter

    # Apply blur
    if FULL_BG_BLUR > 0:
        img = img.filter(ImageFilter.GaussianBlur(FULL_BG_BLUR))

    # Adjust brightness
    if BG_BRIGHTNESS != 1.0:
        enhancer = ImageEnhance.Brightness(img)
        img = enhancer.enhance(BG_BRIGHTNESS)

    # Adjust contrast
    if BG_CONTRAST != 1.0:
        enhancer = ImageEnhance.Contrast(img)
        img = enhancer.enhance(BG_CONTRAST)

    # Adjust saturation
    if BG_SATURATION != 1.0:
        enhancer = ImageEnhance.Color(img)
        img = enhancer.enhance(BG_SATURATION)

    # Add vignette effect
    if USE_VIGNETTE:
        img = img.convert('RGBA')
        vignette = Image.new('RGBA', img.size, (0, 0, 0, 0))
        draw = ImageDraw.Draw(vignette)

        width, height = img.size
        center_x, center_y = width // 2, height // 2
        max_distance = ((width/2)**2 + (height/2)**2)**0.5

        # Create radial gradient
        for y in range(height):
            for x in range(width):
                distance = ((x - center_x)**2 + (y - center_y)**2)**0.5
                alpha = int(min(255, (distance / max_distance) * 255 * VIGNETTE_STRENGTH))
                draw.point((x, y), fill=(0, 0, 0, alpha))

        img = Image.alpha_composite(img, vignette)

    # Add gradient overlay
    if USE_GRADIENT_OVERLAY:
        img = img.convert('RGBA')
        gradient = Image.new('RGBA', img.size)
        draw = ImageDraw.Draw(gradient)

        height = img.size[1]
        for y in range(height):
            # Top to bottom gradient
            alpha = int((y / height) * GRADIENT_OPACITY)
            draw.line([(0, y), (img.size[0], y)], fill=(*GRADIENT_COLOR, alpha))

        img = Image.alpha_composite(img, gradient)

    return img


def generate_quiz():
    """Generate quiz using the professional template"""

    # Check template exists
    if not os.path.exists(TEMPLATE_PATH):
        print(f"Error: {TEMPLATE_PATH} not found!")
        return

    # Load template
    img = Image.open(TEMPLATE_PATH)

    # Apply background (image or solid color)
    bg_applied = False

    # Try to use background image first
    if USE_FULL_BACKGROUND and os.path.exists(FULL_BG_PATH):
        bg_full = Image.open(FULL_BG_PATH)

        # Resize background to match template dimensions
        bg_full = bg_full.resize(img.size, Image.Resampling.LANCZOS)

        # Apply professional effects to background
        bg_full = apply_professional_effects(bg_full)
        bg_applied = True

    # Use solid color background if enabled or as fallback
    elif USE_SOLID_BACKGROUND or (USE_FULL_BACKGROUND and not os.path.exists(FULL_BG_PATH)):
        bg_full = Image.new('RGB', img.size, SOLID_BG_COLOR)
        bg_full = bg_full.convert('RGBA')
        bg_applied = True

    # Apply background if one was created
    if bg_applied:
        # Remove black from template if enabled
        if REMOVE_BLACK_FROM_TEMPLATE:
            img = img.convert('RGBA')
            img_data = img.getdata()

            new_data = []
            for item in img_data:
                # Check if pixel is black (or near black based on threshold)
                if item[0] <= BLACK_THRESHOLD and item[1] <= BLACK_THRESHOLD and item[2] <= BLACK_THRESHOLD:
                    # Make black pixels transparent
                    new_data.append((item[0], item[1], item[2], 0))
                else:
                    # Keep other pixels as-is
                    new_data.append(item)

            img.putdata(new_data)

        # Apply background opacity
        if FULL_BG_OPACITY < 255:
            bg_full = bg_full.convert('RGBA')
            alpha = bg_full.split()[3] if bg_full.mode == 'RGBA' else Image.new('L', bg_full.size, 255)
            alpha = alpha.point(lambda p: int(p * FULL_BG_OPACITY / 255))
            bg_full.putalpha(alpha)

        # Composite background with template
        bg_full = bg_full.convert('RGBA')
        img = img.convert('RGBA')
        img = Image.alpha_composite(bg_full, img)

    draw = ImageDraw.Draw(img)

    # Generate or use custom quiz data
    if USE_RANDOM_NUMBER:
        # Generate random number
        hidden_number = random.randint(MIN_NUMBER, MAX_NUMBER)

        # Generate wrong options
        options = [hidden_number]
        while len(options) < 4:
            wrong = random.randint(MIN_NUMBER, MAX_NUMBER)
            if wrong not in options:
                options.append(wrong)
        random.shuffle(options)
    else:
        # Use custom data
        hidden_number = CUSTOM_ANSWER
        options = [CUSTOM_OPTION_A, CUSTOM_OPTION_B, CUSTOM_OPTION_C, CUSTOM_OPTION_D]

    # Load fonts with Hindi support
    try:
        # For numbers, use default font (numbers are same in English and Hindi)
        number_font = ImageFont.truetype(FONT_PATH, NUMBER_FONT_SIZE)

        # For question text, detect language and use appropriate font
        question_font = get_font_for_text(QUESTION_TEXT, FONT_PATH, HINDI_FONT_PATH, QUESTION_FONT_SIZE)

        # For options, detect if any contain Hindi text
        options_text = str(options)
        option_font = get_font_for_text(options_text, FONT_PATH, HINDI_FONT_PATH, OPTION_FONT_SIZE)

        print(f"✓ Fonts loaded successfully")
        if detect_hindi(QUESTION_TEXT):
            print(f"  Hindi text detected in question - using Noto Sans Devanagari font")
    except Exception as e:
        print(f"Font loading failed: {e}")
        print("Trying system fonts...")
        try:
            number_font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", NUMBER_FONT_SIZE)
            question_font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", QUESTION_FONT_SIZE)
            option_font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", OPTION_FONT_SIZE)
        except:
            print("Error: Could not load fonts!")
            return

    # 1. Draw number with background image (only if SHOW_NUMBER or SHOW_NUMBER_BG is True)
    number_text = str(hidden_number)

    # Get text dimensions
    bbox = draw.textbbox((0, 0), number_text, font=number_font)
    text_width = bbox[2] - bbox[0]
    text_height = bbox[3] - bbox[1]

    # Draw number background if enabled
    if SHOW_NUMBER_BG and USE_BG_IMAGE and os.path.exists(BG_IMAGE_PATH):
        # Load background image
        bg_img = Image.open(BG_IMAGE_PATH)

        # Calculate background dimensions
        if BG_WIDTH > 0:
            bg_width = BG_WIDTH
        else:
            bg_width = text_width + 100  # Default padding

        if BG_HEIGHT > 0:
            bg_height = BG_HEIGHT
        else:
            bg_height = text_height + 60  # Default padding

        # Position background from top
        bg_x1 = NUMBER_X_POSITION - (bg_width // 2)
        bg_y1 = BG_Y_POSITION

        # Resize background to fit
        bg_resized = bg_img.resize((bg_width, bg_height), Image.Resampling.LANCZOS)

        # Add rounded corners if specified
        if BG_CORNER_RADIUS > 0:
            bg_resized = add_rounded_corners(bg_resized, BG_CORNER_RADIUS)

        # Convert image to RGBA for pasting
        img = img.convert('RGBA')

        # Paste with transparency
        img.paste(bg_resized, (bg_x1, bg_y1), bg_resized if bg_resized.mode == 'RGBA' else None)
        draw = ImageDraw.Draw(img)

        # Calculate number position INSIDE the background
        if NUMBER_LEFT_MARGIN == 0:
            # Center horizontally inside background
            number_x = bg_x1 + (bg_width - text_width) // 2
        else:
            # Use left margin
            number_x = bg_x1 + NUMBER_LEFT_MARGIN

        # Position from top of background
        number_y = bg_y1 + NUMBER_TOP_MARGIN

    else:
        # No background - use absolute positioning
        number_x = NUMBER_X_POSITION - (text_width // 2)
        number_y = NUMBER_Y_POSITION

    # Draw semi-transparent number (only if SHOW_NUMBER is True)
    if SHOW_NUMBER:
        number_layer = Image.new('RGBA', (1344, 768), (0, 0, 0, 0))
        number_draw = ImageDraw.Draw(number_layer)
        number_draw.text((number_x, number_y), number_text,
                         fill=(*NUMBER_COLOR, NUMBER_OPACITY), font=number_font)

        # Composite onto main image
        img = Image.alpha_composite(img.convert('RGBA'), number_layer).convert('RGB')
        draw = ImageDraw.Draw(img)

    # 2. Draw question text with configurable color and opacity (with automatic line wrapping)
    # Use QUESTION_MAX_WIDTH for text wrapping
    max_question_width = QUESTION_MAX_WIDTH

    # Wrap text into multiple lines if needed
    question_lines = wrap_text(QUESTION_TEXT, question_font, max_question_width)

    # Calculate total height of all lines
    line_heights = []
    line_widths = []
    for line in question_lines:
        bbox = draw.textbbox((0, 0), line, font=question_font)
        line_heights.append(bbox[3] - bbox[1])
        line_widths.append(bbox[2] - bbox[0])

    line_spacing = 15  # Space between lines (increased for better readability)
    total_text_height = sum(line_heights) + (len(question_lines) - 1) * line_spacing

    # Start position (centered vertically)
    start_y = QUESTION_Y_CENTER - total_text_height // 2

    # Create layer for question with opacity
    question_layer = Image.new('RGBA', (1344, 768), (0, 0, 0, 0))
    question_draw = ImageDraw.Draw(question_layer)

    # Draw each line (centered or left-aligned based on configuration)
    current_y = start_y
    for i, line in enumerate(question_lines):
        # Calculate X position based on alignment setting
        if QUESTION_CENTER_ALIGN:
            # Center each line horizontally
            text_x = (1344 - line_widths[i]) // 2
        else:
            # Left-align from QUESTION_LEFT_SPACING
            text_x = QUESTION_LEFT_SPACING

        # Draw shadow
        question_draw.text((text_x + 2, current_y + 2), line,
                          fill=(*QUESTION_SHADOW_COLOR, QUESTION_OPACITY), font=question_font)
        # Draw main text
        question_draw.text((text_x, current_y), line,
                          fill=(*QUESTION_COLOR, QUESTION_OPACITY), font=question_font)

        current_y += line_heights[i] + line_spacing

    img = Image.alpha_composite(img.convert('RGBA'), question_layer).convert('RGB')
    draw = ImageDraw.Draw(img)

    # 3. Draw options with auto font-size reduction and text wrapping
    option_boxes = [
        (*OPTION_A_BOX, 'A'),
        (*OPTION_B_BOX, 'B'),
        (*OPTION_C_BOX, 'C'),
        (*OPTION_D_BOX, 'D')
    ]

    for i, (x1, y1, x2, y2, label) in enumerate(option_boxes):
        option_text = f"{label}: {options[i]}"
        box_height = y2 - y1
        box_width = x2 - x1

        # Auto-adjust font size if text is too long
        current_font_size = OPTION_FONT_SIZE
        current_option_font = option_font

        # Try reducing font size until text fits within OPTION_MAX_WIDTH or reach minimum
        while current_font_size >= OPTION_MIN_FONT_SIZE:
            current_option_font = get_font_for_text(option_text, FONT_PATH, HINDI_FONT_PATH, current_font_size)
            bbox = current_option_font.getbbox(option_text)
            text_width = bbox[2] - bbox[0]

            if text_width <= OPTION_MAX_WIDTH:
                break
            current_font_size -= 2

        # Wrap text if still too long after font reduction
        option_lines = wrap_text(option_text, current_option_font, OPTION_MAX_WIDTH)

        # Calculate total height of all lines
        line_heights = []
        line_widths = []
        for line in option_lines:
            bbox = current_option_font.getbbox(line)
            line_heights.append(bbox[3] - bbox[1])
            line_widths.append(bbox[2] - bbox[0])

        line_spacing = 5  # Smaller spacing for options
        total_text_height = sum(line_heights) + (len(option_lines) - 1) * line_spacing

        # Position based on left or right option
        if label in ['A', 'C']:
            start_x = x1 + OPTION_AC_LEFT_SPACING
        else:  # B or D
            start_x = x2 - OPTION_MAX_WIDTH - OPTION_BD_RIGHT_SPACING

        # Center vertically in the box
        start_y = y1 + (box_height - total_text_height) // 2

        # Create layer for option with opacity
        option_layer = Image.new('RGBA', (1344, 768), (0, 0, 0, 0))
        option_draw = ImageDraw.Draw(option_layer)

        # Draw each line
        current_y = start_y
        for j, line in enumerate(option_lines):
            # Draw shadow
            option_draw.text((start_x + 2, current_y + 2), line,
                            fill=(*OPTION_SHADOW_COLOR, OPTION_OPACITY), font=current_option_font)
            # Draw main text
            option_draw.text((start_x, current_y), line,
                            fill=(*OPTION_COLOR, OPTION_OPACITY), font=current_option_font)

            current_y += line_heights[j] + line_spacing

        img = Image.alpha_composite(img.convert('RGBA'), option_layer).convert('RGB')
        draw = ImageDraw.Draw(img)

    # Save
    img.save(OUTPUT_PATH, quality=95)
    print(f"\n✅ Quiz generated: {OUTPUT_PATH}")
    print(f"📊 Hidden Number: {hidden_number}")
    print(f"🎯 Options: {options}")
    return OUTPUT_PATH


def parse_arguments():
    """Parse command-line arguments"""
    parser = argparse.ArgumentParser(
        description='KBC-Style Quiz Generator - Create professional quiz images',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Basic usage with defaults
  python3 kbc.py

  # Custom question and options
  python3 kbc.py --question "What is 2+2?" --options 3 4 5 6 --answer 4

  # Custom background and template
  python3 kbc.py --background sunset.jpg --template custom_template.png

  # Adjust positioning
  python3 kbc.py --question-y 300 --option-a-box 80 440 640 550

  # Save to specific location
  python3 kbc.py --output /path/to/quiz.png

  # Load options from JSON file
  python3 kbc.py --config options.json
        """
    )

    # Input/Output files
    parser.add_argument('--template', type=str, help='Path to template image')
    parser.add_argument('--background', type=str, help='Path to full background image')
    parser.add_argument('--bg-image', type=str, help='Path to number area background image')
    parser.add_argument('--output', '-o', type=str, help='Output file path')
    parser.add_argument('--font', type=str, help='Path to font file')

    # Quiz content
    parser.add_argument('--question', '-q', type=str, help='Question text')
    parser.add_argument('--options', nargs=4, type=str, help='Four options (space-separated, can be numbers or text)')
    parser.add_argument('--answer', '-a', type=str, help='Correct answer (must match one option)')
    parser.add_argument('--random', action='store_true', help='Generate random number and options')
    parser.add_argument('--min-number', type=int, help='Minimum random number')
    parser.add_argument('--max-number', type=int, help='Maximum random number')

    # Background settings
    parser.add_argument('--use-full-bg', type=lambda x: x.lower() == 'true', help='Use full background (true/false)')
    parser.add_argument('--bg-opacity', type=int, help='Background opacity (0-255)')
    parser.add_argument('--bg-blur', type=int, help='Background blur amount (0-10)')
    parser.add_argument('--remove-black', type=lambda x: x.lower() == 'true', help='Remove black from template (true/false)')
    parser.add_argument('--black-threshold', type=int, help='Black removal threshold (0-50)')
    parser.add_argument('--use-solid-bg', type=lambda x: x.lower() == 'true', help='Use solid color background (true/false)')
    parser.add_argument('--solid-bg-color', nargs=3, type=int, help='Solid background RGB color (R G B)')

    # Background effects
    parser.add_argument('--bg-brightness', type=float, help='Background brightness (0.5-1.5)')
    parser.add_argument('--bg-contrast', type=float, help='Background contrast (0.5-1.5)')
    parser.add_argument('--bg-saturation', type=float, help='Background saturation (0.0-1.5)')
    parser.add_argument('--use-vignette', type=lambda x: x.lower() == 'true', help='Use vignette effect (true/false)')
    parser.add_argument('--vignette-strength', type=float, help='Vignette strength (0.0-1.0)')
    parser.add_argument('--use-gradient', type=lambda x: x.lower() == 'true', help='Use gradient overlay (true/false)')
    parser.add_argument('--gradient-color', nargs=3, type=int, help='Gradient RGB color (R G B)')
    parser.add_argument('--gradient-opacity', type=int, help='Gradient opacity (0-255)')

    # Number settings
    parser.add_argument('--show-number', type=lambda x: x.lower() == 'true', help='Show/hide the hidden number (true/false)')
    parser.add_argument('--number-font-size', type=int, help='Hidden number font size')
    parser.add_argument('--number-x', type=int, help='Number horizontal position')
    parser.add_argument('--number-y', type=int, help='Number vertical position')
    parser.add_argument('--number-opacity', type=int, help='Number opacity (0-255)')
    parser.add_argument('--number-color', nargs=3, type=int, help='Number RGB color (R G B)')

    # Number background settings
    parser.add_argument('--show-number-bg', type=lambda x: x.lower() == 'true', help='Show/hide the number background image (true/false)')
    parser.add_argument('--use-bg-image', type=lambda x: x.lower() == 'true', help='Use background image for number area (true/false)')
    parser.add_argument('--bg-y-position', type=int, help='Background Y position from top')
    parser.add_argument('--bg-width', type=int, help='Background width')
    parser.add_argument('--bg-height', type=int, help='Background height')
    parser.add_argument('--bg-corner-radius', type=int, help='Background corner radius')
    parser.add_argument('--number-top-margin', type=int, help='Number top margin inside background')
    parser.add_argument('--number-left-margin', type=int, help='Number left margin inside background')

    # Question settings
    parser.add_argument('--question-font-size', type=int, help='Question font size')
    parser.add_argument('--question-x', type=int, help='Question left spacing')
    parser.add_argument('--question-y', type=int, help='Question Y center position')
    parser.add_argument('--question-max-width', type=int, help='Maximum width for question text before wrapping')
    parser.add_argument('--question-center', type=lambda x: x.lower() == 'true', help='Center align multi-line questions (true/false)')
    parser.add_argument('--question-opacity', type=int, help='Question opacity (0-255)')
    parser.add_argument('--question-color', nargs=3, type=int, help='Question RGB color (R G B)')
    parser.add_argument('--question-shadow-color', nargs=3, type=int, help='Question shadow RGB color (R G B)')

    # Option settings
    parser.add_argument('--option-font-size', type=int, help='Option font size')
    parser.add_argument('--option-min-font-size', type=int, help='Minimum option font size')
    parser.add_argument('--option-max-width', type=int, help='Maximum width for option text')
    parser.add_argument('--option-ac-spacing', type=int, help='Options A & C left spacing')
    parser.add_argument('--option-bd-spacing', type=int, help='Options B & D right spacing')
    parser.add_argument('--option-opacity', type=int, help='Option opacity (0-255)')
    parser.add_argument('--option-color', nargs=3, type=int, help='Option RGB color (R G B)')
    parser.add_argument('--option-shadow-color', nargs=3, type=int, help='Option shadow RGB color (R G B)')

    # Option box positions
    parser.add_argument('--option-a-box', nargs=4, type=int, help='Option A box (x1 y1 x2 y2)')
    parser.add_argument('--option-b-box', nargs=4, type=int, help='Option B box (x1 y1 x2 y2)')
    parser.add_argument('--option-c-box', nargs=4, type=int, help='Option C box (x1 y1 x2 y2)')
    parser.add_argument('--option-d-box', nargs=4, type=int, help='Option D box (x1 y1 x2 y2)')

    # Config file
    parser.add_argument('--config', type=str, help='Load configuration from JSON file')

    return parser.parse_args()


def load_config_from_file(config_file):
    """Load configuration from JSON file"""
    with open(config_file, 'r') as f:
        return json.load(f)


def apply_arguments(args):
    """Apply command-line arguments to global configuration"""
    global TEMPLATE_PATH, BG_IMAGE_PATH, OUTPUT_PATH, FONT_PATH
    global USE_FULL_BACKGROUND, FULL_BG_PATH, FULL_BG_OPACITY, FULL_BG_BLUR
    global REMOVE_BLACK_FROM_TEMPLATE, BLACK_THRESHOLD
    global USE_SOLID_BACKGROUND, SOLID_BG_COLOR
    global BG_BRIGHTNESS, BG_CONTRAST, BG_SATURATION
    global USE_VIGNETTE, VIGNETTE_STRENGTH
    global USE_GRADIENT_OVERLAY, GRADIENT_COLOR, GRADIENT_OPACITY
    global SHOW_NUMBER, NUMBER_FONT_SIZE, NUMBER_X_POSITION, NUMBER_Y_POSITION
    global NUMBER_OPACITY, NUMBER_COLOR
    global SHOW_NUMBER_BG, USE_BG_IMAGE, BG_Y_POSITION, BG_WIDTH, BG_HEIGHT, BG_CORNER_RADIUS
    global NUMBER_TOP_MARGIN, NUMBER_LEFT_MARGIN
    global QUESTION_FONT_SIZE, QUESTION_LEFT_SPACING, QUESTION_Y_CENTER, QUESTION_CENTER_ALIGN, QUESTION_MAX_WIDTH
    global QUESTION_OPACITY, QUESTION_COLOR, QUESTION_SHADOW_COLOR
    global OPTION_FONT_SIZE, OPTION_MIN_FONT_SIZE, OPTION_MAX_WIDTH, OPTION_AC_LEFT_SPACING, OPTION_BD_RIGHT_SPACING
    global OPTION_OPACITY, OPTION_COLOR, OPTION_SHADOW_COLOR
    global OPTION_A_BOX, OPTION_B_BOX, OPTION_C_BOX, OPTION_D_BOX
    global QUESTION_TEXT, USE_RANDOM_NUMBER, MIN_NUMBER, MAX_NUMBER
    global CUSTOM_ANSWER, CUSTOM_OPTION_A, CUSTOM_OPTION_B, CUSTOM_OPTION_C, CUSTOM_OPTION_D

    # Load config file first if provided
    if args.config:
        config = load_config_from_file(args.config)
        for key, value in config.items():
            if hasattr(args, key.lower()):
                setattr(args, key.lower(), value)

    # Input/Output files
    if args.template: TEMPLATE_PATH = args.template
    if args.bg_image: BG_IMAGE_PATH = args.bg_image
    if args.background: FULL_BG_PATH = args.background
    if args.output: OUTPUT_PATH = args.output
    if args.font: FONT_PATH = args.font

    # Quiz content
    if args.question: QUESTION_TEXT = args.question
    if args.random: USE_RANDOM_NUMBER = True
    if args.min_number: MIN_NUMBER = args.min_number
    if args.max_number: MAX_NUMBER = args.max_number

    if args.options:
        USE_RANDOM_NUMBER = False
        CUSTOM_OPTION_A, CUSTOM_OPTION_B, CUSTOM_OPTION_C, CUSTOM_OPTION_D = args.options
        if args.answer:
            CUSTOM_ANSWER = args.answer
        else:
            CUSTOM_ANSWER = args.options[0]  # Default to first option

    # Background settings
    if args.use_full_bg is not None: USE_FULL_BACKGROUND = args.use_full_bg
    if args.bg_opacity is not None: FULL_BG_OPACITY = args.bg_opacity
    if args.bg_blur is not None: FULL_BG_BLUR = args.bg_blur
    if args.remove_black is not None: REMOVE_BLACK_FROM_TEMPLATE = args.remove_black
    if args.black_threshold is not None: BLACK_THRESHOLD = args.black_threshold
    if args.use_solid_bg is not None: USE_SOLID_BACKGROUND = args.use_solid_bg
    if args.solid_bg_color: SOLID_BG_COLOR = tuple(args.solid_bg_color)

    # Background effects
    if args.bg_brightness is not None: BG_BRIGHTNESS = args.bg_brightness
    if args.bg_contrast is not None: BG_CONTRAST = args.bg_contrast
    if args.bg_saturation is not None: BG_SATURATION = args.bg_saturation
    if args.use_vignette is not None: USE_VIGNETTE = args.use_vignette
    if args.vignette_strength is not None: VIGNETTE_STRENGTH = args.vignette_strength
    if args.use_gradient is not None: USE_GRADIENT_OVERLAY = args.use_gradient
    if args.gradient_color: GRADIENT_COLOR = tuple(args.gradient_color)
    if args.gradient_opacity is not None: GRADIENT_OPACITY = args.gradient_opacity

    # Number settings
    if args.show_number is not None: SHOW_NUMBER = args.show_number
    if args.number_font_size: NUMBER_FONT_SIZE = args.number_font_size
    if args.number_x is not None: NUMBER_X_POSITION = args.number_x
    if args.number_y is not None: NUMBER_Y_POSITION = args.number_y
    if args.number_opacity is not None: NUMBER_OPACITY = args.number_opacity
    if args.number_color: NUMBER_COLOR = tuple(args.number_color)

    # Number background settings
    if args.show_number_bg is not None: SHOW_NUMBER_BG = args.show_number_bg
    if args.use_bg_image is not None: USE_BG_IMAGE = args.use_bg_image
    if args.bg_y_position is not None: BG_Y_POSITION = args.bg_y_position
    if args.bg_width is not None: BG_WIDTH = args.bg_width
    if args.bg_height is not None: BG_HEIGHT = args.bg_height
    if args.bg_corner_radius is not None: BG_CORNER_RADIUS = args.bg_corner_radius
    if args.number_top_margin is not None: NUMBER_TOP_MARGIN = args.number_top_margin
    if args.number_left_margin is not None: NUMBER_LEFT_MARGIN = args.number_left_margin

    # Question settings
    if args.question_font_size: QUESTION_FONT_SIZE = args.question_font_size
    if args.question_x is not None: QUESTION_LEFT_SPACING = args.question_x
    if args.question_y is not None: QUESTION_Y_CENTER = args.question_y
    if args.question_max_width is not None: QUESTION_MAX_WIDTH = args.question_max_width
    if args.question_center is not None: QUESTION_CENTER_ALIGN = args.question_center
    if args.question_opacity is not None: QUESTION_OPACITY = args.question_opacity
    if args.question_color: QUESTION_COLOR = tuple(args.question_color)
    if args.question_shadow_color: QUESTION_SHADOW_COLOR = tuple(args.question_shadow_color)

    # Option settings
    if args.option_font_size: OPTION_FONT_SIZE = args.option_font_size
    if args.option_min_font_size is not None: OPTION_MIN_FONT_SIZE = args.option_min_font_size
    if args.option_max_width is not None: OPTION_MAX_WIDTH = args.option_max_width
    if args.option_ac_spacing is not None: OPTION_AC_LEFT_SPACING = args.option_ac_spacing
    if args.option_bd_spacing is not None: OPTION_BD_RIGHT_SPACING = args.option_bd_spacing
    if args.option_opacity is not None: OPTION_OPACITY = args.option_opacity
    if args.option_color: OPTION_COLOR = tuple(args.option_color)
    if args.option_shadow_color: OPTION_SHADOW_COLOR = tuple(args.option_shadow_color)

    # Option box positions
    if args.option_a_box: OPTION_A_BOX = tuple(args.option_a_box)
    if args.option_b_box: OPTION_B_BOX = tuple(args.option_b_box)
    if args.option_c_box: OPTION_C_BOX = tuple(args.option_c_box)
    if args.option_d_box: OPTION_D_BOX = tuple(args.option_d_box)


if __name__ == "__main__":
    # Parse arguments and apply them
    args = parse_arguments()
    apply_arguments(args)

    # Generate quiz
    generate_quiz()
