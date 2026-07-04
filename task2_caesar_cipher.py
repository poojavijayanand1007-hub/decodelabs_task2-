# Task 1: Caesar Cipher Encryption & Decryption
# Internship Project - DecodeLabs

def encrypt(text, shift):
    result = ""
    for char in text:
        if char.isalpha():  # Only shift letters
            base = ord('A') if char.isupper() else ord('a')
            result += chr((ord(char) - base + shift) % 26 + base)
        else:
            result += char  # Keep spaces/punctuation unchanged
    return result

def decrypt(text, shift):
    result = ""
    for char in text:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            result += chr((ord(char) - base - shift) % 26 + base)
        else:
            result += char
    return result

# Example usage
if __name__ == "__main__":
    plaintext = input("Enter text to encrypt: ")
    shift = int(input("Enter shift key (e.g., 3): "))

    encrypted = encrypt(plaintext, shift)
    decrypted = decrypt(encrypted, shift)

    print("\n--- Results ---")
    print("Plaintext :", plaintext)
    print("Encrypted :", encrypted)
    print("Decrypted :", decrypted)
