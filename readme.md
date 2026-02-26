# OMT

![Python](https://img.shields.io/badge/python-3670A0?style=for-the-badge&logo=python&logoColor=ffdd54)
![FFmpeg](https://img.shields.io/badge/FFmpeg-007808?style=for-the-badge&logo=ffmpeg&logoColor=white)
![Status](https://img.shields.io/badge/Status-Under%20Development-orange?style=for-the-badge)

> **Note:** This project is currently **under development**. Features may change, and bug reports are welcome!

OMT is a utility designed to convert old digital camera video files (`.AVI`) and their corresponding thumbnails (`.THM`) into modern `.MP4` files. It preserves the original metadata (like the "Date Taken") and attaches the thumbnail as cover art.

## Features

- **Metadata Preservation**: Extracts the "DateTimeOriginal" from `.THM` files and applies it as the creation time in the `.MP4`.
- **Thumbnail Integration**: Attaches the `.THM` image as a video attachment/cover art.
- **Auto-Organization**: Moves original files to a numbered archive format (`vid0.avi`, `thm0.thm`, etc.) after successful conversion to prevent reprocessing.
- **Batch Processing**: Scans the `media/` directory and processes all matching pairs.

## Prerequisites

- **Python 3.x**
- **FFmpeg**: Must be installed on your system and available in your PATH.
- **Python Libraries**:
  - `exifread`
  - `ffmpeg-python`

## Installation

1. Clone this repository.
2. Create and activate a virtual environment:
   ```bash
   python -m venv env
   source env/bin/activate
   ```
3. Install dependencies:
   ```bash
   pip install exifread ffmpeg-python
   ```

## Usage

1. Place your `.AVI` and `.THM` files in the `media/` folder.
2. Run the script:
   ```bash
   python main.py
   ```
3. Your converted videos will appear in the `output/` folder.

## License

This project is licensed under the Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International (CC BY-NC-SA 4.0) license. See the `LICENSE` file for details.
