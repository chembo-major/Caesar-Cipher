
"""
CAESAR CIPHER IMPLEMENTATION
============================
A professional-grade implementation of the Caesar cipher algorithm
with robust input validation, error handling, and user-friendly interface.

Features:
- Strict shift key validation (1-26 only)
- Case-sensitive encryption/decryption
- Special character preservation
- Continuous operation mode
- Clean, professional output formatting
"""

import sys
from typing import Union

class CaesarCipher:
    """
    A professional implementation of the Caesar Cipher algorithm.
    Provides encryption and decryption of text messages with shift keys.
    """
    
    def __init__(self):
        self.MIN_SHIFT = 1
        self.MAX_SHIFT = 26
        
    def transform(self, text: str, shift_key: int, mode: str = 'encrypt') -> str:
        """
        Core cipher transformation algorithm
        Args:
            text: Input message to transform
            shift_key: Cryptographic key (1-26)
            mode: 'encrypt' or 'decrypt'
        Returns:
            Transformed string
        """
        result = []
        shift_key = shift_key if mode == 'encrypt' else -shift_key
        
        for char in text:
            if char.isupper():
                result.append(chr((ord(char) + shift_key - 65) % 26 + 65))
            elif char.islower():
                result.append(chr((ord(char) + shift_key - 97) % 26 + 97))
            else:
                result.append(char)
        return ''.join(result)
    
    def validate_shift_key(self, key_input: str) -> Union[int, None]:
        """
        Strict shift key validation (1-26 only)
        Args:
            key_input: User's shift key input
        Returns:
            Validated integer key or None if invalid
        """
        if not key_input.isdigit():
            return None
        key = int(key_input)
        return key if self.MIN_SHIFT <= key <= self.MAX_SHIFT else None

class CipherInterface:
    """Handles user interaction and program flow"""
    
    def __init__(self):
        self.cipher = CaesarCipher()
        
    def display_banner(self):
        """Show professional program header"""
        print("\n" + "═" * 50)
        print(" CAESAR CIPHER CRYPTOGRAPHIC TOOL ".center(50))
        print("═" * 50)
        print(f"• Valid shift keys: {self.cipher.MIN_SHIFT}-{self.cipher.MAX_SHIFT}")
        print("• Preserves case and special characters")
        print("═" * 50 + "\n")
        
    def get_user_choice(self) -> str:
        """Get and validate main menu choice"""
        while True:
            print("MAIN MENU:")
            print("1. Encrypt message")
            print("2. Decrypt message")
            print("3. Exit program")
            choice = input("\nEnter your choice (1-3): ").strip()
            
            if choice in ('1', '2', '3'):
                return choice
            print("\n⚠️  Invalid input! Please enter 1, 2, or 3.\n")
    
    def get_shift_key(self) -> int:
        """Get and validate cryptographic shift key"""
        while True:
            key_input = input(f"Enter shift key ({self.cipher.MIN_SHIFT}-{self.cipher.MAX_SHIFT}): ").strip()
            validated_key = self.cipher.validate_shift_key(key_input)
            
            if validated_key is not None:
                return validated_key
            print(f"\n⚠️  Invalid shift key! Must be between {self.cipher.MIN_SHIFT} and {self.cipher.MAX_SHIFT}.\n")
    
    def run(self):
        """Main program execution loop"""
        self.display_banner()
        
        while True:
            choice = self.get_user_choice()
            
            if choice == '3':
                print("\n" + "═" * 50)
                print("Thank you for using the Caesar Cipher Tool!".center(50))
                print("═" * 50 + "\n")
                break
                
            message = input("\nEnter your message: ")
            shift_key = self.get_shift_key()
            
            if choice == '1':
                result = self.cipher.transform(message, shift_key, 'encrypt')
                print("\n" + "═" * 50)
                print("ENCRYPTION RESULTS".center(50))
                print("═" * 50)
                print(f"Original:  {message}")
                print(f"Encrypted: {result}")
                print(f"Shift Key: {shift_key}")
            else:
                result = self.cipher.transform(message, shift_key, 'decrypt')
                print("\n" + "═" * 50)
                print("DECRYPTION RESULTS".center(50))
                print("═" * 50)
                print(f"Original:  {message}")
                print(f"Decrypted: {result}")
                print(f"Shift Key: {shift_key}")
            
            input("\nPress Enter to continue...")

if __name__ == "__main__":
    try:
        app = CipherInterface()
        app.run()
    except KeyboardInterrupt:
        print("\n\nProgram terminated by user.")
        sys.exit(0)
    except Exception as e:
        print(f"\nAn unexpected error occurred: {str(e)}")
        sys.exit(1)
    finally:
        input("\nPress any key to exit...")