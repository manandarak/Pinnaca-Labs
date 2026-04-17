# PDF Bounding Box Extraction (No LLM)

## Overview

This project extracts unstructured data from PDFs using bounding boxes and converts them into images, which are then referenced in a Markdown file.

## Features

* Works without any LLM
* Extracts layout blocks from PDF
* Saves each block as an image
* Generates a Markdown file linking all extracted blocks

## Tech Stack

* Python
* PyMuPDF (fitz)

## Installation

```bash
pip install pymupdf
```

## Usage

1. Place your PDF as `input.pdf`
2. Run:

```bash
python main.py
```

## Output Structure

```
output/
 ├── images/
 │   ├── page0_block0.png
 │   ├── page0_block1.png
 ├── output.md
```

## How It Works

* Reads PDF pages
* Extracts bounding boxes using PyMuPDF
* Crops each region
* Saves as images
* Links them in Markdown

## When to Use

* Text-based PDFs
* Structured documents

## Limitations

* Does not classify content (table, image, text)
* Not ideal for scanned PDFs

## Future Improvements

* Table detection
* Layout classification
* OCR integration for scanned PDFs
* CNN-based layout detection (YOLO, Detectron2)

## Notes

For scanned PDFs, consider using OpenCV or LayoutParser instead.


- by Manan Darak