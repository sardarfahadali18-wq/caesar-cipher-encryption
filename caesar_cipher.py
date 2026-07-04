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

# Main Program
text = input("Enter your text: ")
shift = int(input("Enter shift value (e.g. 3): "))

encrypted_text = encrypt(text, shift)
decrypted_text = decrypt(encrypted_text, shift)

print("\nOriginal Text  :", text)
print("Encrypted Text :", encrypted_text)
print("Decrypted Text :", decrypted_text)