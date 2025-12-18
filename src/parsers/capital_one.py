from src.parsers.base import BaseStatementParser
from src.models.statement import StatementData
from datetime import datetime
import re

class CapitalOneParser(BaseStatementParser):
    def parse(self) -> StatementData:
        self.extract_text()
        
        balance = self._find_amount(r"New Balance\s+\$([\d,]+\.\d{2})")
        
        due_date_str = self._find_date(r"Payment Due Date\s+([A-Za-z]+\s\d{1,2},\s\d{4})")
        due_date = None
        if due_date_str:
            try:
                due_date = datetime.strptime(due_date_str, "%b %d, %Y").date()
            except ValueError:
                pass

        statement_date_str = self._find_date(r"Statement Date\s+([A-Za-z]+\s\d{1,2},\s\d{4})")
        statement_date = None
        if statement_date_str:
             try:
                statement_date = datetime.strptime(statement_date_str, "%b %d, %Y").date()
             except ValueError:
                pass
        
        account_match = re.search(r"Account Number\s+.*\s+(\d{4})", self.text_content)
        account_last_4 = account_match.group(1) if account_match else None

        return StatementData(
            provider_name="Capital One",
            statement_date=statement_date,
            payment_due_date=due_date,
            total_balance=balance,
            account_last_4=account_last_4
        )
