import sys
import os
import tkinter as tk
from tkinter import filedialog, messagebox
import fitz  # PyMuPDF
from PIL import Image
import io

def add_watermark(pdf_path):
    # Hide the main tkinter window
    root = tk.Tk()
    root.withdraw()

    # Check if a file was provided
    if not pdf_path:
        messagebox.showerror("錯誤", "請將 PDF 檔案拖曳到此 Script 上！")
        return

    if not pdf_path.lower().endswith(".pdf"):
        messagebox.showerror("錯誤", f"不支援的檔案格式：{pdf_path}\n請提供 PDF 檔案。")
        return

    if not os.path.exists(pdf_path):
        messagebox.showerror("錯誤", f"找不到檔案：{pdf_path}")
        return

    # Ask the user to select a watermark image
    image_path = filedialog.askopenfilename(
        title="選擇浮水印圖片",
        filetypes=[("Image files", "*.jpg *.jpeg *.png *.bmp *.webp"), ("All files", "*.*")]
    )

    if not image_path:
        print("未選擇圖片，取消操作。")
        return

    try:
        # Load and process the image with Pillow
        img = Image.open(image_path)

        # Convert to RGBA to support transparency
        if img.mode != 'RGBA':
            img = img.convert('RGBA')

        # Set transparency to 50%
        alpha = img.split()[3]
        alpha = alpha.point(lambda p: p * 0.5)
        img.putalpha(alpha)

        # Save the processed image to a byte stream
        img_byte_arr = io.BytesIO()
        img.save(img_byte_arr, format='PNG')
        img_bytes = img_byte_arr.getvalue()

        # Get original image dimensions to maintain aspect ratio
        img_width, img_height = img.size

        # Open the PDF
        pdf_document = fitz.open(pdf_path)

        # Iterate through all pages
        for page_num in range(len(pdf_document)):
            page = pdf_document.load_page(page_num)

            # Get page dimensions
            page_rect = page.rect
            page_width = page_rect.width
            page_height = page_rect.height

            # Determine watermark dimensions (e.g., max 80% of page width or height)
            scale = min((page_width * 0.8) / img_width, (page_height * 0.8) / img_height)
            watermark_width = img_width * scale
            watermark_height = img_height * scale

            # Calculate coordinates to center the watermark
            x0 = (page_width - watermark_width) / 2
            y0 = (page_height - watermark_height) / 2
            x1 = x0 + watermark_width
            y1 = y0 + watermark_height

            rect = fitz.Rect(x0, y0, x1, y1)

            # Insert the image into the page
            page.insert_image(rect, stream=img_bytes, keep_proportion=True)

        # Generate output file name
        base, ext = os.path.splitext(pdf_path)
        output_path = f"{base}_watermarked{ext}"

        # Save the modified PDF
        pdf_document.save(output_path)
        pdf_document.close()

        messagebox.showinfo("成功", f"浮水印已成功加入！\n檔案儲存為：\n{output_path}")
        print(f"Success: Saved to {output_path}")

    except Exception as e:
        messagebox.showerror("錯誤", f"處理檔案時發生錯誤：\n{str(e)}")
        print(f"Error: {e}")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        # User dragged a file onto the script
        pdf_file_path = sys.argv[1]
    else:
        # No file dragged, show error
        pdf_file_path = None

    add_watermark(pdf_file_path)
