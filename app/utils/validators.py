import re
from typing import Any, Dict, List
from pydantic import validator


def validate_email_format(email: str) -> str:
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    if not re.match(pattern, email):
        raise ValueError('Invalid email format')
    return email.lower()


def validate_username(username: str) -> str:
    if len(username) < 3:
        raise ValueError('Username must be at least 3 characters long')
    if len(username) > 20:
        raise ValueError('Username must be less than 20 characters long')
    if not re.match(r'^[a-zA-Z0-9_-]+$', username):
        raise ValueError('Username can only contain letters, numbers, hyphens, and underscores')
    return username


def validate_name(name: str) -> str:
    if len(name) < 1:
        raise ValueError('Name cannot be empty')
    if len(name) > 50:
        raise ValueError('Name must be less than 50 characters long')
    return name.strip()


def sanitize_html_input(text: str) -> str:
    """Basic HTML sanitization for user inputs"""
    if not text:
        return text
    
    # Remove potentially dangerous HTML tags and scripts
    dangerous_patterns = [
        r'<script[^>]*>.*?</script>',
        r'<iframe[^>]*>.*?</iframe>',
        r'<object[^>]*>.*?</object>',
        r'<embed[^>]*>.*?</embed>',
        r'javascript:',
        r'on\w+\s*=',
    ]
    
    for pattern in dangerous_patterns:
        text = re.sub(pattern, '', text, flags=re.IGNORECASE | re.DOTALL)
    
    return text.strip()