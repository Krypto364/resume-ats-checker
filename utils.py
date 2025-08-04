from pdf2image import convert_from_bytes

def convert_pdf_to_jpg(pdf_file):
    return convert_from_bytes(pdf_file.read(), dpi=200)
