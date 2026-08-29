import random
import string

def generate_password(length, use_digits=True, use_symbols=True):
    characters = string.ascii_letters  # Contains uppercase and lowercase letters
    
    if use_digits:
        characters += string.digits
    if use_symbols:
        characters += string.punctuation

    password = ''.join(random.choice(characters) for _ in range(length))
    return password

def main():
    print("=== PASSWORD GENERATOR ===")
    
    try:
        length = int(input("Enter desired password length: "))
        if length < 4:
            print("[!] Password length should be at least 4 characters.")
            return
            
        include_digits = input("Include numbers? (y/n): ").strip().lower() == 'y'
        include_symbols = input("Include special symbols? (y/n): ").strip().lower() == 'y'

        password = generate_password(length, include_digits, include_symbols)
        print(f"\n[+] Generated Password: {password}")
        
    except ValueError:
        print("[!] Invalid input. Please enter a valid number for length.")

if __name__ == "__main__":
    main()
