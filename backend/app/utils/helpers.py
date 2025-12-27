import os
from datetime import datetime

def format_date(date):
    """Format datetime to string"""
    if isinstance(date, datetime):
        return date.strftime('%Y-%m-%d %H:%M:%S')
    return str(date)

def ensure_dir(directory):
    """Ensure directory exists"""
    if not os.path.exists(directory):
        os.makedirs(directory)
    return directory

def clean_text(text):
    """Clean and normalize text"""
    if not text:
        return ""
    return " ".join(text.split())

def calculate_percentage(part, whole):
    """Calculate percentage"""
    if whole == 0:
        return 0
    return round((part / whole) * 100, 2)