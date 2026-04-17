import fitz
import os

pdf_path = "input.pdf"
output_dir = "output"
img_dir = os.path.join(output_dir, "images")

os.makedirs(img_dir, exist_ok=True)

doc = fitz.open(pdf_path)
md_lines = []

for pno, page in enumerate(doc):
    blocks = page.get_text("blocks")
    
    for i, b in enumerate(blocks):
        x0, y0, x1, y1, text, *_ = b
        rect = fitz.Rect(x0, y0, x1, y1)

        pix = page.get_pixmap(clip=rect)
        img_name = f"page{pno}_block{i}.png"
        img_path = os.path.join(img_dir, img_name)
        pix.save(img_path)

        md_lines.append(f"![{img_name}](images/{img_name})\n")

with open(os.path.join(output_dir, "output.md"), "w") as f:
    f.write("\n".join(md_lines))
    
# for better accuracy we can have CNN model like YOLO, etc but need kind of training data and lots of pre=processing tecnhiques.

