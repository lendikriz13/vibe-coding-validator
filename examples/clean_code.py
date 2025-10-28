"""
User authentication module with secure practices.
"""
import os
import hashlib
import secrets
from typing import Optional

class UserAuthenticator:
    """Handles user authentication securely."""
    
    def __init__(self):
        """Initialize authenticator with environment-based config."""
        self.secret_key = os.getenv('SECRET_KEY')
        if not self.secret_key:
            raise ValueError("SECRET_KEY environment variable not set")
    
    def hash_password(self, password: str) -> str:
        """
        Hash a password using SHA-256 with salt.
        
        Args:
            password: Plain text password to hash
            
        Returns:
            Hashed password string
        """
        salt = secrets.token_hex(16)
        pwd_hash = hashlib.sha256(f"{password}{salt}".encode()).hexdigest()
        return f"{salt}${pwd_hash}"
    
    def verify_password(self, password: str, hashed: str) -> bool:
        """
        Verify a password against its hash.
        
        Args:
            password: Plain text password to verify
            hashed: Previously hashed password
            
        Returns:
            True if password matches, False otherwise
        """
        try:
            salt, pwd_hash = hashed.split('$')
            new_hash = hashlib.sha256(f"{password}{salt}".encode()).hexdigest()
            return new_hash == pwd_hash
        except ValueError:
            return False
    
    def sanitize_input(self, user_input: str) -> str:
        """
        Sanitize user input to prevent injection attacks.
        
        Args:
            user_input: Raw user input string
            
        Returns:
            Sanitized string safe for database queries
        """
        dangerous_chars = ["'", '"', ";", "--", "/*", "*/"]
        sanitized = user_input
        for char in dangerous_chars:
            sanitized = sanitized.replace(char, "")
        return sanitized.strip()

def main():
    """Example usage."""
    auth = UserAuthenticator()
    
    # Hash a password
    hashed = auth.hash_password("user_password_123")
    print(f"Password hashed successfully")
    
    # Verify password
    is_valid = auth.verify_password("user_password_123", hashed)
    print(f"Password verification: {is_valid}")

if __name__ == "__main__":
    main()