# ID File Stamp

ID File Stamp is a Python-based command-line tool designed to add
custom text watermarks to ID card images.

This tool helps protect personal identification documents from
unauthorized reuse by applying repeated diagonal watermarks.

## Features

- Add custom text watermarks to ID card images.
- Automatically include the current date in Indonesian format.
- Customize watermark opacity, angle, and text size.
- Generate repeated diagonal watermarks.
- Support custom output file paths.
- Disable automatic date watermarks when needed.
- Simple command-line interface (CLI).

## Requirements

- Python 3
- pip (Python Package Manager)
- Pillow >=10.0.0,<13.0.0

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/thomas-m21/ID-File-Stamp.git
```

### 2. Navigate to the Project Directory

```bash
cd ID-File-Stamp
```

### 3. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

## Usage

### 1. Interactive Mode

Run the script without arguments:

```bash
python idstemp.py
```

The program will prompt you to enter:

- Custom watermark text.
- Path to the ID card image.

### 2. Basic Usage

```bash
python idstemp.py -w "FOR VERIFICATION ONLY" -f "id_card.jpg"
```

This command applies a repeated watermark to the specified image.

### 3. Custom Output File

```bash
python idstemp.py -w "CONFIDENTIAL" -f "id_card.jpg" -o "output.png"
```

### 4. Customize Watermark Opacity

```bash
python idstemp.py -w "FOR VERIFICATION ONLY" -f "id_card.jpg" --opacity 100
```

Opacity ranges from 0 (transparent) to 255 (opaque).

Default: 115

### 5. Customize Watermark Angle

```bash
python idstemp.py -w "FOR VERIFICATION ONLY" -f "id_card.jpg" --angle 45
```

Default angle: 28 degrees.

### 6. Customize Watermark Scale

```bash
python idstemp.py -w "FOR VERIFICATION ONLY" -f "id_card.jpg" --scale 2.0
```

Default scale: 1.5

### 7. Disable Automatic Date

```bash
python idstemp.py -w "FOR VERIFICATION ONLY" -f "id_card.jpg" --no-date
```

## Command-Line Arguments

|     Argument      |            Description            |       Default     |
|-------------------|-----------------------------------|-------------------|
| `-w`, `--word`    | Custom watermark text             |      Required     |
| `-f`, `--file`    | Input image path                  |      Required     |
| `-o`, `--output`  | Output image path                 |   Auto-generated  |
| `--angle`         | Watermark rotation angle          |         28        |
| `--opacity`       | Watermark transparency (0-255)    |        115        |
| `--scale`         | Watermark text size multiplier    |        1.5        |
| `--no-date`       | Disable automatic date watermark  |       False       |

Note: If `-w` or `-f` is omitted, the program prompts for its value.

## Output

By default, the processed image is saved in the same directory
as the original image.

Example:

Input:
`id_card.jpg`

Output:
`id_card_stempel.png`

The generated image is saved in PNG format by default.

## Project Structure

```text
ID-File-Stamp/
├── idstemp.py
├── requirements.txt
└── README.md
```

## Disclaimer

This tool is intended for personal document protection and
educational purposes only.

Only process identification documents that you own or have
permission to modify.

Do not upload real identification documents containing
sensitive personal information to public repositories.

Watermarking may help discourage unauthorized reuse,
but it does not guarantee protection against document misuse.

## Author

Developed by [thomas-m21](https://github.com/thomas-m21).