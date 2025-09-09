import pdfplumber
import re

def get_customer_from_page(page):
    """
    Extract customer ID from a PDF page.
    Looks for a line like: "Customer ID: CUST-0001"
    """
    text = page.extract_text()
    if not text:
        return "Unknown"

    # Search for "Customer ID: <id>"
    match = re.search(r"Customer ID:\s*([A-Z0-9\-]+)", text)
    if match:
        return match.group(1).strip()
    return "Unknown"

def extract_customers_from_pdf(pdf_path):
    """
    Return a mapping of customer_id -> list of page numbers
    Example: {"CUST-0001": [1,2,3], "CUST-0002": [4,5]}
    """
    customer_pages = {}
    with pdfplumber.open(pdf_path) as pdf:
        for i, page in enumerate(pdf.pages):
            customer_id = get_customer_from_page(page)
            if customer_id not in customer_pages:
                customer_pages[customer_id] = []
            customer_pages[customer_id].append(i + 1)  # 1-indexed

    return customer_pages

# Example usage
if __name__ == "__main__":
    pdf_file = "uploads/sample.pdf"
    result = extract_customers_from_pdf(pdf_file)
    print(result)
