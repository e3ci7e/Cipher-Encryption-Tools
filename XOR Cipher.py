import base64

def xor_cipher(text_bytes: bytes, key_bytes: bytes) -> bytes:
    return bytes(
        text_bytes[i] ^ key_bytes[i % len(key_bytes)] 
        for i in range(len(text_bytes))
)

def xor_encrypt(text: str, key: str) -> str:
    text_bytes = text.encode('utf-8')
    key_bytes = key.encode('utf-8')
    xored = xor_cipher(text_bytes, key_bytes)
    return base64.b64encode(xored).decode('ascii')

text = input("Input Text for Encryption\n")
key = input("Input Key\n")
xor_encryption = xor_encrypt(text, key)
print("Encrypted Text", xor_encryption)
        
