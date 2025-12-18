# Credit Card Statement Parser

## Objective
Build a PDF parser that extracts 5 key data points from credit card statements across 5 major credit card issuers.

## Supported Providers
1. Chase
2. American Express
3. Citi
4. Capital One
5. Wells Fargo

## Extracted Data Points
1. Provider Name
2. Statement Date
3. Payment Due Date
4. Total Balance
5. Account Last 4 Digits

## Project Structure
- `src/models`: Data models using Pydantic.
- `src/parsers`: Parser implementations for each provider.
- `samples`: Directory for PDF statements.
- `main.py`: Main entry point to run the parser.
- `generate_samples.py`: Utility to generate mock PDF statements for testing.

## Setup & Usage

1. **Install Dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Generate Mock Samples:**
   Since real bank statements are sensitive, this project includes a generator for mock statements.
   ```bash
   python generate_samples.py
   ```

3. **Run the Parser:**
   
   To parse a specific PDF file:
   ```bash
   python main.py path/to/statement.pdf
   ```

   To run on all files in the `samples` directory (default behavior):
   ```bash
   python main.py
   ```

## Implementation Details
- The project uses `pdfplumber` for robust text extraction.
- A `BaseStatementParser` class defines the interface and common utilities.
- Specific provider parsers inherit from the base class and implement regex-based extraction logic tailored to each provider's format.
- `main.py` includes a heuristic to automatically detect the provider based on the PDF content.
