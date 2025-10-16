# KBC Quiz Generator - Quick Reference

## Most Common Commands

### 1. Basic Usage (Default Settings)
```bash
python3 kbc.py
```

### 2. Custom Question & Options
```bash
python3 kbc.py --question "YOUR QUESTION?" --options 111111 222222 333333 444444 --answer 222222
```

### 3. Change Background Image
```bash
python3 kbc.py --background /path/to/your/image.jpg
```

### 4. Adjust Background Blur
```bash
python3 kbc.py --bg-blur 5
```

### 5. Make Number More/Less Visible
```bash
# More visible
python3 kbc.py --number-opacity 40

# Less visible (harder)
python3 kbc.py --number-opacity 10
```

### 6. Custom Output File
```bash
python3 kbc.py --output my_quiz.png
```

### 7. Use JSON Config
```bash
python3 kbc.py --config example_config.json
```

### 8. Random Number Quiz
```bash
python3 kbc.py --random --min-number 100000 --max-number 999999
```

### 9. Disable Black Removal
```bash
python3 kbc.py --remove-black false
```

### 10. Combine Multiple Options
```bash
python3 kbc.py \
  --background sunset.jpg \
  --question "Find the number!" \
  --bg-blur 7 \
  --number-opacity 30 \
  --output final_quiz.png
```

### 11. Custom Quiz (No Number) - General Knowledge
```bash
python3 kbc.py \
  --show-number false \
  --show-number-bg false \
  --question "What is the capital of France?" \
  --options 1 2 3 4 \
  --answer 2
```

### 12. Hide Number But Keep Background
```bash
python3 kbc.py \
  --show-number false \
  --question "Who painted the Mona Lisa?"
```

## Quick Settings Reference

| What to Change | Argument | Values |
|----------------|----------|---------|
| Background image | `--background` | File path |
| Template image | `--template` | File path |
| Question text | `--question` | Text string |
| Options | `--options` | 4 numbers |
| Correct answer | `--answer` | One number |
| Output file | `--output` | File path |
| **Show/hide number** | `--show-number` | **true/false** |
| **Show/hide number bg** | `--show-number-bg` | **true/false** |
| Background blur | `--bg-blur` | 0-10 |
| Number visibility | `--number-opacity` | 0-255 |
| Remove black | `--remove-black` | true/false |
| Black threshold | `--black-threshold` | 0-50 |
| Background brightness | `--bg-brightness` | 0.5-1.5 |
| Background contrast | `--bg-contrast` | 0.5-1.5 |
| Vignette effect | `--use-vignette` | true/false |

## Boolean Arguments
When passing true/false values, use lowercase:
```bash
--remove-black true
--use-vignette false
```

## Color Arguments (RGB)
Pass three numbers (Red Green Blue), each 0-255:
```bash
--question-color 255 255 255    # White
--option-color 200 255 200      # Light green
--solid-bg-color 20 30 60       # Dark blue
```

## Position Arguments (Box Coordinates)
Pass four numbers (x1 y1 x2 y2):
```bash
--option-a-box 100 450 650 560
```

## Get Full Help
```bash
python3 kbc.py --help
```

## Example JSON Config

Create `my_config.json`:
```json
{
  "question": "YOUR QUESTION HERE",
  "options": [100000, 200000, 300000, 400000],
  "answer": 200000,
  "background": "/Users/asif/Downloads/images.jpeg",
  "bg_blur": 5,
  "number_opacity": 25,
  "output": "my_quiz.png"
}
```

Then run:
```bash
python3 kbc.py --config my_config.json
```

## Tips

1. **Start simple** - Use defaults first, then customize
2. **Background blur** - 3-5 is best for professional look
3. **Number opacity** - 15-30 is good difficulty range
4. **JSON config** - Best for reusing same settings
5. **Test settings** - Try different values to find what works best

## Files in Your Directory

- `kbc.py` - Main script
- `template.png` - Your quiz template
- `example_config.json` - Sample configuration
- `README.md` - Full documentation
- `QUICK_REFERENCE.md` - This file

## Need More Help?

See [README.md](README.md) for complete documentation with all arguments and detailed examples.
