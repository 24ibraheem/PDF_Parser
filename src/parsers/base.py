from abc import ABC, abstractmethod
import pdfplumber
from src.models.statement import StatementData
from typing import Optional
import re

class BaseStatementParser(ABC):
    def __init__(self, file_path: str):
        self.file_path = file_path
        self.text_content = ""

    def extract_text(self):
        """Extracts text from the PDF using pdfplumber."""
        with pdfplumber.open(self.file_path) as pdf:
            full_text = []
            for page in pdf.pages:
                full_text.append(page.extract_text())
            self.text_content = "\n".join(full_text)

    @abstractmethod
    def parse(self) -> StatementData:
        """Parses the extracted text and returns a StatementData object."""
        pass

    def _find_amount(self, pattern: str) -> Optional[float]:
        """Helper to find currency amounts."""
        match = re.search(pattern, self.text_content, re.IGNORECASE)
        if match:
            amount_str = match.group(1).replace(',', '').replace('$', '')
            try:
                return float(amount_str)
            except ValueError:
                return None
        return None

    def _find_date(self, pattern: str) -> Optional[str]:
        """Helper to find dates (returns string, parsing to date obj can be done in specific parser)."""
        match = re.search(pattern, self.text_content, re.IGNORECASE)
        if match:
            return match.group(1)
        return None
