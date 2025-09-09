from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas

def generate_dummy_pdf(output_path="sample_customers.pdf"):
    c = canvas.Canvas(output_path, pagesize=letter)
    width, height = letter

    # Customer 1 - 4 pages
    for i in range(1, 5):
        c.setFont("Helvetica", 12)
        c.drawString(100, height - 100, f"Customer ID: CUST-0001")
        c.drawString(100, height - 120, f"Statement Page {i} of 4")
        c.drawString(100, height - 140, f"(Body content for CUST-0001, page {i})")
        c.showPage()

    # Customer 2 - 3 pages
    for i in range(1, 4):
        c.setFont("Helvetica", 12)
        c.drawString(100, height - 100, f"Customer ID: CUST-0002")
        c.drawString(100, height - 120, f"Statement Page {i} of 3")
        c.drawString(100, height - 140, f"(Body content for CUST-0002, page {i})")
        c.showPage()

    # Customer 3 - 6 page
    c.setFont("Helvetica", 12)
    c.drawString(100, height - 100, f"Customer ID: CUST-0003")
    c.drawString(100, height - 120, f"Statement Page 1 of 5")
    c.drawString(100, height - 140, f"(Body content for CUST-0003, page 1)")
    c.showPage()

    c.save()
    print(f"Dummy PDF generated: {output_path}")

# Run function
if __name__ == "__main__":
    generate_dummy_pdf("sample_customers.pdf")
