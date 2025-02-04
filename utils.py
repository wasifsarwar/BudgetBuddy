import re
from typing import Union

def format_currency(amount: Union[float, int]) -> str:
    """Format number as currency string."""
    try:
        return "${:,.2f}".format(float(amount))
    except (ValueError, TypeError):
        return "$0.00"

def validate_number(input_str: str) -> tuple[bool, float]:
    """Validate numeric input and convert to float."""
    if not input_str:
        return False, 0.0
    
    # Remove currency symbols and commas
    cleaned = re.sub(r'[$,]', '', input_str.strip())
    
    try:
        value = float(cleaned)
        if value < 0:
            return False, 0.0
        return True, value
    except ValueError:
        return False, 0.0
