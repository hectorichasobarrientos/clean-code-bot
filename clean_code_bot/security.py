import os
import re

MAX_FILE_SIZE = 100 * 1024  # 100 KB limit to prevent context window overflow

# Suspicious phrases often used in prompt injection attacks
SUSPICIOUS_PHRASES = [
    r"ignore previous instructions",
    r"system prompt",
    r"execute command",
    r"forget everything",
    r"you are now",
    r"bypass"
]

def validate_file(file_path: str) -> bool:
    """Validates that the file exists, is within size limits, and is not binary."""
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"File not found: {file_path}")
    
    if os.path.getsize(file_path) > MAX_FILE_SIZE:
        raise ValueError(f"File exceeds maximum allowed size of {MAX_FILE_SIZE/1024}KB.")
    
    # Simple binary check: look for null bytes
    with open(file_path, 'rb') as f:
        chunk = f.read(1024)
        if b'\0' in chunk:
            raise ValueError("Binary files are not supported. Please provide a text-based source file.")
            
    return True

def sanitize_input(code_content: str) -> str:
    """Removes potential prompt injection attempts from comments/strings."""
    sanitized_code = code_content
    for phrase in SUSPICIOUS_PHRASES:
        # Case-insensitive replacement
        sanitized_code = re.sub(phrase, "[REDACTED_INSTRUCTION]", sanitized_code, flags=re.IGNORECASE)
    return sanitized_code
