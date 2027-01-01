# Image Caption Tool

A lightweight desktop app built with **Python**, **Tkinter**, and **Pillow** for quickly captioning image datasets for image generation / LoRA training.

## Features
- Browse folders of `.jpg`, `.jpeg`, `.png`, and `.webp` images with sorted ordering and a progress counter.
- Proportional image preview that scales to fit without stretching.
- Multi-line caption editor that automatically creates/overwrites matching `.txt` sidecar files (e.g., `pic1.jpg` → `pic1.txt`).
- Auto-loads existing `.txt` captions when navigating back to an image.
- Optional trigger-word auto-prefix on save.
- Keyboard shortcuts: `Ctrl+S` to save, `Ctrl+Left` / `Ctrl+Right` to navigate.

## Requirements
- Python 3
- Pillow (`pip install pillow`)

## Usage
```bash
python caption_tool.py
