# KBC-Style Quiz Generator

A professional Python tool to generate KBC (Kaun Banega Crorepati) style quiz images with customizable templates, backgrounds, and text styling.

## Features

- **Fully Customizable**: Control every aspect via command-line arguments or configuration files
- **Professional Effects**: Background blur, vignette, gradients, and color adjustments
- **Template Transparency**: Remove black colors from templates to show custom backgrounds
- **Random or Custom Questions**: Auto-generate or specify your own quiz data
- **Flexible Number Display**: Show/hide the hidden number and background for custom quiz types
- **Flexible Positioning**: Adjust text, boxes, and elements anywhere on the image
- **Multiple Background Options**: Use images, solid colors, or template defaults

## Installation

### Requirements

```bash
pip install Pillow
```

### Files Needed

- `kbc.py` - Main script
- `template.png` - Quiz template (with question boxes, borders, etc.)
- Background images (optional)
- Font file (e.g., DejaVuSans-Bold.ttf)

## Quick Start

### Basic Usage (Use Default Settings)

```bash
python3 kbc.py
```

### Custom Question and Options

```bash
python3 kbc.py --question "What is the capital of France?" --options 1000000 2000000 3000000 4000000 --answer 2000000
```

### Custom Background

```bash
python3 kbc.py --background /path/to/sunset.jpg
```

### Get Help

```bash
python3 kbc.py --help
```

## Command-Line Arguments Reference

### File Paths

| Argument | Type | Description | Example |
|----------|------|-------------|---------|
| `--template` | String | Path to template image | `--template custom_template.png` |
| `--background` | String | Path to full background image | `--background sunset.jpg` |
| `--bg-image` | String | Path to number area background | `--bg-image number_bg.png` |
| `--output`, `-o` | String | Output file path | `--output quiz.png` |
| `--font` | String | Path to font file | `--font arial.ttf` |
| `--config` | String | Load settings from JSON file | `--config settings.json` |

### Quiz Content

| Argument | Type | Description | Example |
|----------|------|-------------|---------|
| `--question`, `-q` | String | Question text | `--question "Guess the number?"` |
| `--options` | 4 Integers | Four option numbers | `--options 100 200 300 400` |
| `--answer`, `-a` | Integer | Correct answer (must match an option) | `--answer 200` |
| `--random` | Flag | Generate random number & options | `--random` |
| `--min-number` | Integer | Minimum random number | `--min-number 100000` |
| `--max-number` | Integer | Maximum random number | `--max-number 999999` |

### Background Settings

| Argument | Type | Description | Default | Example |
|----------|------|-------------|---------|---------|
| `--use-full-bg` | Boolean | Use full background image | `true` | `--use-full-bg true` |
| `--bg-opacity` | 0-255 | Background opacity | `255` | `--bg-opacity 200` |
| `--bg-blur` | 0-10 | Background blur amount | `3` | `--bg-blur 5` |
| `--remove-black` | Boolean | Remove black from template | `true` | `--remove-black true` |
| `--black-threshold` | 0-50 | Black removal threshold | `30` | `--black-threshold 40` |
| `--use-solid-bg` | Boolean | Use solid color background | `false` | `--use-solid-bg true` |
| `--solid-bg-color` | RGB | Solid background color | `10 20 40` | `--solid-bg-color 50 50 100` |

### Background Effects

| Argument | Type | Description | Default | Example |
|----------|------|-------------|---------|---------|
| `--bg-brightness` | 0.5-1.5 | Brightness adjustment | `0.7` | `--bg-brightness 0.8` |
| `--bg-contrast` | 0.5-1.5 | Contrast adjustment | `1.2` | `--bg-contrast 1.3` |
| `--bg-saturation` | 0.0-1.5 | Color saturation | `0.8` | `--bg-saturation 1.0` |
| `--use-vignette` | Boolean | Add vignette effect | `true` | `--use-vignette false` |
| `--vignette-strength` | 0.0-1.0 | Vignette intensity | `0.5` | `--vignette-strength 0.7` |
| `--use-gradient` | Boolean | Add gradient overlay | `true` | `--use-gradient false` |
| `--gradient-color` | RGB | Gradient color | `0 0 50` | `--gradient-color 10 10 60` |
| `--gradient-opacity` | 0-255 | Gradient opacity | `100` | `--gradient-opacity 150` |

### Hidden Number Settings

| Argument | Type | Description | Default | Example |
|----------|------|-------------|---------|---------|
| `--show-number` | Boolean | Show/hide the hidden number | `true` | `--show-number false` |
| `--number-font-size` | Integer | Font size for hidden number | `160` | `--number-font-size 180` |
| `--number-x` | Integer | Horizontal position | `672` | `--number-x 700` |
| `--number-y` | Integer | Vertical position | `10` | `--number-y 20` |
| `--number-opacity` | 0-255 | Number opacity | `18` | `--number-opacity 25` |
| `--number-color` | RGB | Number color | `255 255 255` | `--number-color 200 200 200` |

### Number Background Area

| Argument | Type | Description | Default | Example |
|----------|------|-------------|---------|---------|
| `--show-number-bg` | Boolean | Show/hide number background image | `true` | `--show-number-bg false` |
| `--use-bg-image` | Boolean | Use background image for number | `true` | `--use-bg-image false` |
| `--bg-y-position` | Integer | Background Y position from top | `20` | `--bg-y-position 30` |
| `--bg-width` | Integer | Background width (0=auto) | `800` | `--bg-width 900` |
| `--bg-height` | Integer | Background height (0=auto) | `200` | `--bg-height 220` |
| `--bg-corner-radius` | Integer | Corner radius | `15` | `--bg-corner-radius 20` |
| `--number-top-margin` | Integer | Space from top of background | `10` | `--number-top-margin 15` |
| `--number-left-margin` | Integer | Space from left (0=center) | `0` | `--number-left-margin 20` |

### Question Text Settings

| Argument | Type | Description | Default | Example |
|----------|------|-------------|---------|---------|
| `--question-font-size` | Integer | Question font size | `38` | `--question-font-size 42` |
| `--question-x` | Integer | Question left spacing | `360` | `--question-x 400` |
| `--question-y` | Integer | Question Y center position | `305` | `--question-y 320` |
| `--question-opacity` | 0-255 | Question opacity | `255` | `--question-opacity 240` |
| `--question-color` | RGB | Question text color | `255 255 255` | `--question-color 240 240 255` |
| `--question-shadow-color` | RGB | Question shadow color | `0 0 0` | `--question-shadow-color 50 50 50` |

### Option Settings

| Argument | Type | Description | Default | Example |
|----------|------|-------------|---------|---------|
| `--option-font-size` | Integer | Option font size | `45` | `--option-font-size 48` |
| `--option-ac-spacing` | Integer | Options A & C left spacing | `200` | `--option-ac-spacing 220` |
| `--option-bd-spacing` | Integer | Options B & D right spacing | `230` | `--option-bd-spacing 250` |
| `--option-opacity` | 0-255 | Option opacity | `255` | `--option-opacity 240` |
| `--option-color` | RGB | Option text color | `255 255 255` | `--option-color 240 240 255` |
| `--option-shadow-color` | RGB | Option shadow color | `0 0 0` | `--option-shadow-color 50 50 50` |

### Option Box Positions

| Argument | Type | Description | Default | Example |
|----------|------|-------------|---------|---------|
| `--option-a-box` | 4 Integers | Option A box (x1 y1 x2 y2) | `80 440 640 550` | `--option-a-box 100 450 650 560` |
| `--option-b-box` | 4 Integers | Option B box (x1 y1 x2 y2) | `704 440 1260 550` | `--option-b-box 720 450 1270 560` |
| `--option-c-box` | 4 Integers | Option C box (x1 y1 x2 y2) | `80 580 640 690` | `--option-c-box 100 590 650 700` |
| `--option-d-box` | 4 Integers | Option D box (x1 y1 x2 y2) | `704 580 1260 690` | `--option-d-box 720 590 1270 700` |

## Usage Examples

### 1. Basic Random Quiz
```bash
python3 kbc.py --random
```

### 2. Custom Question with Specific Options
```bash
python3 kbc.py \
  --question "How many planets in solar system?" \
  --options 6 7 8 9 \
  --answer 8
```

### 3. Use Custom Background Image
```bash
python3 kbc.py \
  --background /Users/asif/Downloads/images.jpeg \
  --remove-black true \
  --bg-blur 5
```

### 4. Adjust Background Effects
```bash
python3 kbc.py \
  --bg-brightness 0.6 \
  --bg-contrast 1.3 \
  --bg-saturation 0.9 \
  --vignette-strength 0.7
```

### 5. Change Text Colors and Opacity
```bash
python3 kbc.py \
  --question-color 255 200 100 \
  --option-color 200 255 200 \
  --number-opacity 30
```

### 6. Reposition Elements
```bash
python3 kbc.py \
  --question-y 320 \
  --number-y 30 \
  --option-a-box 100 460 660 570
```

### 7. Custom Output Location
```bash
python3 kbc.py \
  --output /Users/asif/Desktop/my_quiz.png
```

### 8. Use Solid Color Background
```bash
python3 kbc.py \
  --use-solid-bg true \
  --solid-bg-color 20 30 60 \
  --remove-black true
```

### 9. Disable Background Effects
```bash
python3 kbc.py \
  --use-vignette false \
  --use-gradient false \
  --bg-blur 0
```

### 10. Complete Custom Quiz
```bash
python3 kbc.py \
  --template template.png \
  --background sunset.jpg \
  --question "CAN U FIND THE HIDDEN NUMBER?" \
  --options 123456 234567 345678 456789 \
  --answer 345678 \
  --output final_quiz.png \
  --bg-blur 4 \
  --remove-black true \
  --number-opacity 20
```

## Custom Quiz Types (Non-Number Quizzes)

You can now create custom quiz types that don't involve number guessing! Perfect for general knowledge, trivia, or any other question format.

### Use Cases:
- General knowledge quizzes
- Trivia questions
- Educational content
- Any non-number-based quiz format

### Hide Both Number and Background (Clean Look)
```bash
python3 kbc.py \
  --show-number false \
  --show-number-bg false \
  --question "What is the capital of France?" \
  --options 1 2 3 4
```
**Note:** When hiding the number, options can be any integers (they represent A, B, C, D).

### Hide Only the Number (Keep Background)
```bash
python3 kbc.py \
  --show-number false \
  --show-number-bg true \
  --question "Who painted the Mona Lisa?" \
  --options 1 2 3 4
```

### Hide Only the Background (Show Number)
```bash
python3 kbc.py \
  --show-number true \
  --show-number-bg false \
  --number-opacity 30
```

### Complete Custom Quiz Example (General Knowledge)
```bash
python3 kbc.py \
  --show-number false \
  --show-number-bg false \
  --question "Which planet is known as the Red Planet?" \
  --options 1 2 3 4 \
  --answer 3 \
  --background space.jpg \
  --remove-black true \
  --output mars_quiz.png
```

**Pro Tip:** When using `--show-number false`, the options are just placeholders. You can use 1, 2, 3, 4 or any numbers since they won't be displayed - only the option labels (A, B, C, D) matter!

## Using JSON Configuration File

Create a JSON file with your settings:

**config.json:**
```json
{
  "question": "What is the hidden number?",
  "options": [100000, 200000, 300000, 400000],
  "answer": 200000,
  "background": "/Users/asif/Downloads/images.jpeg",
  "bg_blur": 5,
  "bg_brightness": 0.8,
  "remove_black": true,
  "black_threshold": 35,
  "number_opacity": 25,
  "output": "my_quiz.png"
}
```

Then run:
```bash
python3 kbc.py --config config.json
```

You can also override config file settings with command-line arguments:
```bash
python3 kbc.py --config config.json --number-opacity 30
```

## Tips & Best Practices

### 1. Background Images
- Use high-resolution images (1344x768 or larger)
- The script will automatically resize to fit
- Recommended blur: 3-5 for professional look

### 2. Removing Black from Template
- Set `--remove-black true` to make black areas transparent
- Adjust `--black-threshold` (0-50) to control what counts as "black"
- Lower threshold = only pure black removed
- Higher threshold = darker grays also removed

### 3. Number Opacity
- Default is very low (18) to make it challenging
- Range: 0 (invisible) to 255 (fully visible)
- Sweet spot: 15-30 for good difficulty

### 4. Text Positioning
- Image size is 1344x768 pixels
- Center X is at 672
- Use `--question-y` to move question up/down
- Box coordinates are (x1, y1, x2, y2)

### 5. Color Values
- All colors use RGB format (Red Green Blue)
- Each value is 0-255
- Examples:
  - White: `255 255 255`
  - Black: `0 0 0`
  - Red: `255 0 0`
  - Blue: `0 0 255`

### 6. Background Effects
- Brightness: `0.5` = darker, `1.0` = normal, `1.5` = brighter
- Contrast: `0.5` = low, `1.0` = normal, `1.5` = high
- Saturation: `0.0` = grayscale, `1.0` = normal, `1.5` = vibrant
- Vignette: Darkens edges, spotlight center
- Gradient: Adds depth with top-to-bottom fade

## Troubleshooting

### Font Not Found
```bash
# Specify custom font path
python3 kbc.py --font /path/to/your/font.ttf
```

### Background Image Not Loading
- Check the file path is correct
- Ensure the file exists
- Supported formats: PNG, JPG, JPEG

### Template Not Found
```bash
# Specify template location
python3 kbc.py --template /path/to/template.png
```

### Black Not Being Removed
- Increase `--black-threshold` value
- Check that `--remove-black true` is set
- Ensure template has RGBA support

## Output

The script generates:
- A PNG image at the specified output path (default: `kbc_quiz_final.png`)
- Console output showing:
  - Hidden number
  - All four options
  - Success message

## License

Free to use and modify for personal and commercial projects.

## Credits

Created for generating professional KBC-style quiz images with full customization support.
