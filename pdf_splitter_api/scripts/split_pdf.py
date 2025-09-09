from PyPDF2 import PdfReader, PdfWriter
import os
from scripts.extract_customer import extract_customers_from_pdf

def split_pdf_by_customer(pdf_path, mapping=None):
    """Split PDF per customer; if mapping not given, auto-detect."""
    reader = PdfReader(pdf_path)
    customer_files = {}

    if mapping is None:
        mapping = extract_customers_from_pdf(pdf_path)

    for customer, pages in mapping.items():
        writer = PdfWriter()
        for page_num in pages:
            writer.add_page(reader.pages[page_num - 1])
        output_path = os.path.join("uploads", f"{customer}.pdf")
        os.makedirs("uploads", exist_ok=True)
        with open(output_path, "wb") as f:
            writer.write(f)
        customer_files[customer] = output_path

    return customer_files
