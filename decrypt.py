from cryptography.fernet import Fernet
import hashlib
import base64

def generate_key(password):
    return base64.urlsafe_b64encode(hashlib.sha256(password.encode()).digest())

def decrypt_file(password):
    try:
        key = Fernet(generate_key(password))
        
        with open('encrypted/encrypted_file.enc', 'rb') as file:
            encrypted_data = file.read()
        
        decrypted_data = key.decrypt(encrypted_data)
        
        with open('decrypted/output.txt', 'wb') as file:
            file.write(decrypted_data)

        print("✅ File Decrypted Successfully!")

    except Exception as e:
        print("❌ Error:", str(e))
        print("⚠️ Possible reasons:")
        print("- Wrong password")
        print("- Encrypted file missing")

password = input("Enter password: ")
decrypt_file(password)
