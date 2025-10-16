def ceasar_encrypt(text: str, shift: int) -> str:
    encryption_shift = shift % 26

    result_chars = []

    for ch in text:
        if 'a' <= ch <= 'z':
            original_number = ord(ch) - ord('a')
            encrypted_number = (original_number + encryption_shift) % 26
            new_ch = chr(encrypted_number + ord('a'))
            result_chars.append(new_ch)

        elif 'A' <= ch <= 'Z':
            original_number = ord(ch) - ord('A')
            encrypted_number = (original_number + encryption_shift) % 26
            new_ch = chr(encrypted_number + ord('A'))
            result_chars.append(new_ch)

    else:
        result_chars.append(ch)

    encrypted_text= ''.join(result_chars)

    return encrypted_text

text = input ("Input Text to be Encrypted\n")
shift = int(input("Input Shift"))
encrypted = ceasar_encrypt(text, shift)

print("Encypted Text:", encrypted)
        
