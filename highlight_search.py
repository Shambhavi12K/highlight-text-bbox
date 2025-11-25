
import fitz  
import pytesseract
from PIL import Image, ImageDraw
import os
import argparse
import docx
import openpyxl
from docx2pdf import convert  


pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"


# ----------------------- PDF HIGHLIGHT -----------------------
def highlight_pdf(input_path, query, output_path):
    doc = fitz.open(input_path)

    for page in doc:
        text_instances = page.search_for(query)

        for inst in text_instances:
            annot = page.add_rect_annot(inst)
            annot.set_colors(stroke=(1, 0, 0))  # RED BORDER
            annot.update()

    doc.save(output_path)
    doc.close()


# ----------------------- IMAGE HIGHLIGHT -----------------------
def highlight_image(input_path, query, output_path):
    img = Image.open(input_path)
    data = pytesseract.image_to_data(img, output_type=pytesseract.Output.DICT)

    draw = ImageDraw.Draw(img)

    for i, word in enumerate(data["text"]):
        if query.lower() in word.lower():
            x = data["left"][i]
            y = data["top"][i]
            w = data["width"][i]
            h = data["height"][i]
            draw.rectangle((x, y, x + w, y + h), outline="red", width=3)

    img.save(output_path)


# ----------------------- WORD HIGHLIGHT -----------------------
def highlight_docx(input_path, query, output_path):
    temp_pdf = "temp_conversion.pdf"

    # Convert DOCX → PDF using Microsoft Word
    convert(input_path, temp_pdf)

    highlight_pdf(temp_pdf, query, output_path)

    os.remove(temp_pdf)


# ----------------------- EXCEL HIGHLIGHT -----------------------
def highlight_excel(input_path, query, output_path):
    wb = openpyxl.load_workbook(input_path)
    sheet = wb.active

    # Dump Excel data to text
    text_dump = "\n".join([
        " ".join([str(cell.value) for cell in row])
        for row in sheet.rows
    ])

    # Render text onto an image
    img = Image.new("RGB", (1500, 2000), "white")
    draw = ImageDraw.Draw(img)
    draw.text((10, 10), text_dump, fill="black")

    temp_img = "excel_temp.png"
    img.save(temp_img)

    highlight_image(temp_img, query, output_path)

    os.remove(temp_img)


# ----------------------- MAIN PROGRAM -----------------------
def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True, help="Input file path")
    parser.add_argument("--query", required=True, help="Text to search")
    args = parser.parse_args()

    input_file = args.input
    query = args.query

    name, ext = os.path.splitext(input_file)
    ext = ext.lower().replace(".", "")

    # Default output (PDF)
    output_file = f"{name}_highlighted.pdf"

    if ext == "pdf":
        highlight_pdf(input_file, query, output_file)

    elif ext in ["png", "jpg", "jpeg"]:
        output_file = f"{name}_highlighted.png"
        highlight_image(input_file, query, output_file)

    elif ext == "docx":
        highlight_docx(input_file, query, output_file)

    elif ext == "xlsx":
        output_file = f"{name}_highlighted.png"
        highlight_excel(input_file, query, output_file)

    else:
        print("Unsupported file type!")
        return

    print(f"Done! Output saved as: {output_file}")


if __name__ == "__main__":
    main()
