from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
import os

def create_chase_sample(filename):
    c = canvas.Canvas(filename, pagesize=letter)
    c.drawString(100, 750, "CHASE")
    c.drawString(100, 735, "JP Morgan Chase Bank, N.A.")
    c.drawString(100, 700, "Account Number: 0000 0000 0000 1234")
    c.drawString(100, 680, "Opening/Closing Date 01/01/23 - 01/31/23")
    c.drawString(100, 660, "New Balance $1,234.56")
    c.drawString(100, 640, "Payment Due Date 02/28/2023")
    c.save()

def create_amex_sample(filename):
    c = canvas.Canvas(filename, pagesize=letter)
    c.drawString(100, 750, "American Express")
    c.drawString(100, 700, "Card ending in 10005")
    c.drawString(100, 680, "Closing Date January 31, 2023")
    c.drawString(100, 660, "New Balance $2,345.67")
    c.drawString(100, 640, "Payment Due Date February 28, 2023")
    c.save()

def create_citi_sample(filename):
    c = canvas.Canvas(filename, pagesize=letter)
    c.drawString(100, 750, "Citi")
    c.drawString(100, 735, "Citibank, N.A.")
    c.drawString(100, 700, "Account ending in 5678")
    c.drawString(100, 680, "Statement Date 01/31/2023")
    c.drawString(100, 660, "New Balance $3,456.78")
    c.drawString(100, 640, "Payment Due Date 02/28/2023")
    c.save()

def create_capital_one_sample(filename):
    c = canvas.Canvas(filename, pagesize=letter)
    c.drawString(100, 750, "Capital One")
    c.drawString(100, 700, "Account Number ... 9012")
    c.drawString(100, 680, "Statement Date Jan 31, 2023")
    c.drawString(100, 660, "New Balance $4,567.89")
    c.drawString(100, 640, "Payment Due Date Feb 28, 2023")
    c.save()

def create_wells_fargo_sample(filename):
    c = canvas.Canvas(filename, pagesize=letter)
    c.drawString(100, 750, "Wells Fargo")
    c.drawString(100, 700, "Account Number 0000 0000 0000 3456")
    c.drawString(100, 680, "Statement Period 01/01/2023 - 01/31/2023")
    c.drawString(100, 660, "New Balance $5,678.90")
    c.drawString(100, 640, "Payment Due Date 02/28/2023")
    c.save()

def main():
    if not os.path.exists("samples"):
        os.makedirs("samples")
    
    create_chase_sample("samples/chase_sample.pdf")
    create_amex_sample("samples/amex_sample.pdf")
    create_citi_sample("samples/citi_sample.pdf")
    create_capital_one_sample("samples/capital_one_sample.pdf")
    create_wells_fargo_sample("samples/wells_fargo_sample.pdf")
    
    print("Sample PDFs generated in 'samples/' directory.")

if __name__ == "__main__":
    main()
