from cryptography.fernet import Fernet
import hashlib
import base64

def generate_key(password):
    return base64.urlsafe_b64encode(hashlib.sha256(password.encode()).digest())

def encrypt_file(file_path, password):
    key = Fernet(generate_key(password))
    
    with open(file_path, 'rb') as file:
        data = file.read()
    
    # ✅ THIS LINE IS IMPORTANT
    encrypted_data = key.encrypt(data)
    
    with open('encrypted/encrypted_file.enc', 'wb') as file:
        file.write(encrypted_data)

password = input("Enter password: ")
encrypt_file("sample.txt", password)
print("✅ File Encrypted Successfully!")
