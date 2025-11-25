# Highlight Text with Bounding Boxes (PDF, Image, Excel, Word)

##  Project Overview
This Python project searches for text inside four types of files:

- PDF (.pdf)
- Images (.png, .jpg, .jpeg)
- Word Documents (.docx)
- Excel Files (.xlsx)

Every time the program finds the target text, it draws a **red, unfilled bounding box** as an overlay — **without modifying the original document content**.

This simulates how auditors highlight evidence during document review.

---

## Features
- Highlight text in **PDF** using PyMuPDF.
- Detect and highlight text in **images** using Tesseract OCR.
- Convert **Word documents to PDF**, then highlight.
- Convert **Excel worksheets to image**, then highlight.
- Outputs file with bounding boxes:
  - PDF → highlighted PDF
  - Image → highlighted image
  - Word → highlighted PDF
  - Excel → highlighted image

---

## Requirements

Install all packages using:

```sh
pip install -r requirements.txt


Install Tesseract OCR (Windows):

Download from:
https://github.com/UB-Mannheim/tesseract/wiki

Set Tesseract path in the script:

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

To run the program:

1. Activate Virtual Environment (Windows):

".\venv\Scripts\Activate.ps1"

2. Run the highlighter
PDF:
python highlight_search.py --input examples/sample.pdf --query invoice

Image:
python highlight_search.py --input examples/sample.png --query total

Word:
python highlight_search.py --input examples/sample.docx --query Amount

Excel:
python highlight_search.py --input examples/sample.xlsx --query Total


Folder Structure:

highlight-text-bbox/
│
├── examples/
│      ├── sample.pdf
│      ├── sample.png
│      ├── sample.docx
│      ├── sample.xlsx
|── venv/
├── highlight_search.py
├── README.md
├── requirements.txt

