from transformers import pipeline
from pdf2image import convert_from_path
import tempfile
import os


class ReadTextPipe:
    def __init__(self):
        self.__image_to_text_pipe = pipeline("image-to-text", model="models/nougat-base")

    def __convert_pdf_to_images(self, pdf_path):
        print("Converting pdf to images")
        images = convert_from_path(pdf_path)
        temp_files = []
        for i, img in enumerate(images):
            tmp_path = os.path.join(tempfile.gettempdir(), f"page_{i}.png")
            img.save(tmp_path, "PNG")
            temp_files.append(tmp_path)
        return temp_files
    
    def extract_text_from_pdf(self, pdf_path):
        pages = self.__convert_pdf_to_images(pdf_path)
        print(f"Total pages: {len(pages)}")
        total_pages = len(pages)
        texts = []
        for page in range(0, total_pages):
            print(f"Extracting: {page} / {total_pages}")
            text = self.__image_to_text_pipe(pages[page])[0]["generated_text"]
            texts.append(text)
        return texts
    
