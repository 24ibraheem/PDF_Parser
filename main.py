import os
import sys
import argparse
from src.parsers.chase import ChaseParser
from src.parsers.amex import AmexParser
from src.parsers.citi import CitiParser
from src.parsers.capital_one import CapitalOneParser
from src.parsers.wells_fargo import WellsFargoParser
import pdfplumber

def detect_provider(file_path):
    """
    Simple heuristic to detect provider based on keywords in the first page.
    """
    try:
        with pdfplumber.open(file_path) as pdf:
            if not pdf.pages:
                return None
            text = pdf.pages[0].extract_text()
            if not text:
                return None
            
            text = text.lower()
            if "chase" in text and "jp morgan" in text:
                return ChaseParser
            if "american express" in text or "amex" in text:
                return AmexParser
            if "citi" in text or "citibank" in text:
                return CitiParser
            if "capital one" in text:
                return CapitalOneParser
            if "wells fargo" in text:
                return WellsFargoParser
    except Exception as e:
        print(f"Error reading {file_path}: {e}")
        return None
    return None

def process_file(file_path):
    print(f"--- Processing {os.path.basename(file_path)} ---")
    
    ParserClass = detect_provider(file_path)
    
    if ParserClass:
        print(f"Detected Provider: {ParserClass.__name__.replace('Parser', '')}")
        try:
            parser = ParserClass(file_path)
            data = parser.parse()
            print("Extracted Data:")
            print(f"  Provider: {data.provider_name}")
            print(f"  Statement Date: {data.statement_date}")
            print(f"  Payment Due Date: {data.payment_due_date}")
            print(f"  Total Balance: ${data.total_balance}")
            print(f"  Account Last 4: {data.account_last_4}")
        except Exception as e:
            print(f"Error parsing file: {e}")
    else:
        print("Could not detect provider.")
    print("\n")

def main():
    parser = argparse.ArgumentParser(description="Credit Card Statement Parser")
    parser.add_argument("file", nargs="?", help="Path to the PDF statement file to parse")
    args = parser.parse_args()

    if args.file:
        # Process single file
        if not os.path.exists(args.file):
            print(f"Error: File '{args.file}' not found.")
            return
        process_file(args.file)
    else:
        # Fallback to processing samples directory
        samples_dir = "samples"
        if not os.path.exists(samples_dir):
            print(f"Directory '{samples_dir}' not found.")
            print("Usage: python main.py <path_to_pdf>")
            return

        files = [f for f in os.listdir(samples_dir) if f.endswith(".pdf")]
        
        if not files:
            print("No PDF files found in 'samples' directory.")
            print("Run 'python generate_samples.py' to create mock statements.")
            print("Usage: python main.py <path_to_pdf>")
            return

        print(f"No file specified. Found {len(files)} PDF files in 'samples'. Processing...\n")

        for filename in files:
            file_path = os.path.join(samples_dir, filename)
            process_file(file_path)

if __name__ == "__main__":
    main()
