#!/usr/bin/env python3
import logging
import os
import sys
import pyfiglet
from colorama import Fore, Style, init

# Init colorama
init(autoreset=True)

# Setup logging
logging.basicConfig(filename="caesar_tool.log",
                    level=logging.INFO,
                    format='%(asctime)s - %(levelname)s - %(message)s')

# =============================
# Caesar Cipher Core Functions
# =============================
def encrypt(text, shift):
    result = ""
    for char in text:
        if char.isupper():
            result += chr((ord(char) - 65 + shift) % 26 + 65)
        elif char.islower():
            result += chr((ord(char) - 97 + shift) % 26 + 97)
        else:
            result += char
    return result

def decrypt(text, shift):
    return encrypt(text, -shift)

def process_text(text, shift, mode):
    return encrypt(text, shift) if mode == 'encrypt' else decrypt(text, shift)

def process_file(filepath, shift, mode):
    if not os.path.isfile(filepath):
        return None, f"File '{filepath}' does not exist."
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
        processed_content = process_text(content, shift, mode)
        base, ext = os.path.splitext(filepath)
        suffix = '_enc' if mode == 'encrypt' else '_dec'
        output_file = base + suffix + ext
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(processed_content)
        return output_file, None
    except Exception as e:
        return None, f"Error processing file: {e}"

# =============================
# Main Program
# =============================
def main():
    # Print Banner
    banner = pyfiglet.figlet_format("CEASER CIPHER")
    print(Fore.CYAN + banner)
    banner_width = max(len(line) for line in banner.splitlines())
    print(" " * (banner_width - len("by l1quid")) + Fore.MAGENTA + "by l1quid\n")
    print(Fore.YELLOW + "🔐 Advanced Caesar Cipher Tool")
    print(Fore.YELLOW + "=================================\n")

    # Print menu once
    print(Fore.GREEN + "Available Options:")
    print(Fore.GREEN + "  1) Encrypt Text")
    print(Fore.GREEN + "  2) Decrypt Text")
    print(Fore.GREEN + "  3) Encrypt File")
    print(Fore.GREEN + "  4) Decrypt File")
    print(Fore.GREEN + "  5) Exit\n")

    while True:
        choice = input(Fore.YELLOW + "Choose an option [1-5]: " + Style.RESET_ALL).strip()

        if choice == "5":
            print(Fore.CYAN + "\n👋 Exiting. Goodbye!")
            break

        if choice not in ["1", "2", "3", "4"]:
            print(Fore.RED + "❌ Invalid choice. Try again.\n")
            continue

        # Ask for shift value
        while True:
            shift_str = input(Fore.YELLOW + "Enter shift value (number): " + Style.RESET_ALL).strip()
            if shift_str.lstrip('-').isdigit():
                shift = int(shift_str)
                break
            else:
                print(Fore.RED + "❌ Invalid shift. Must be a number.")

        mode = "encrypt" if choice in ["1", "3"] else "decrypt"

        if choice in ["1", "2"]:  # Text input
            message = input(Fore.YELLOW + "Enter your message: " + Style.RESET_ALL)
            result = process_text(message, shift, mode)
            logging.info(f"{mode.title()}ed text with shift {shift}: '{message}' → '{result}'")
            print(Fore.GREEN + f"\n✅ Result:\n{result}\n")

        else:  # File input
            filepath = input(Fore.YELLOW + "Enter full path to file: " + Style.RESET_ALL).strip()
            output_file, error = process_file(filepath, shift, mode)
            if error:
                print(Fore.RED + f"❌ Error: {error}")
            else:
                logging.info(f"{mode.title()}ed file '{filepath}' with shift {shift}. Output: '{output_file}'")
                print(Fore.GREEN + f"\n✅ Success! Output saved to:\n{output_file}\n")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print(Fore.CYAN + "\n👋 Exiting Caesar Cipher Tool. Goodbye!")
        sys.exit(0)
