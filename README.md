# CipherVault

Browser-based AES-256 file encryption: drop a file, set a password, and encrypt or decrypt it entirely in your browser. No server, no uploads - the cryptography runs locally on your machine.

Built as my BCA final-year project (Yenepoya University).

## What's inside

| File | What it does |
|---|---|
| `index.html` | The CipherVault web app - a single self-contained page (HTML + CSS + JS, CryptoJS AES-256). Open it in any modern browser and use it. |
| `encrypt.py` | Small Python CLI that encrypts `sample.txt` into `encrypted/encrypted_file.enc` using a password-derived key (SHA-256 -> Fernet/AES, `cryptography` library). |
| `decrypt.py` | Reverses it: reads `encrypted/encrypted_file.enc` and writes the original to `decrypted/output.txt`. |
| `sample.txt` | Sample input file for the Python scripts. |

## Use the web app

1. Open `index.html` in a browser (double-click it, no setup needed).
2. Choose a file and enter a password.
3. Click Encrypt to download the encrypted file, or Decrypt to restore one.

Everything happens client-side; the file never leaves your device.

## Use the Python scripts

```bash
pip install cryptography
mkdir -p encrypted decrypted
python3 encrypt.py    # enter a password; writes encrypted/encrypted_file.enc
python3 decrypt.py    # same password; writes decrypted/output.txt
```

## Notes

- The web app and the Python scripts are two separate demos of the same idea (password-based file encryption); their encrypted formats are not interchangeable.
- Both sides derive the key from your password with SHA-256. The web app uses CryptoJS AES-256-CBC with a random IV plus an HMAC tag that detects a wrong password; the Python side uses Fernet (AES-128-CBC + HMAC) from the `cryptography` package.
- This is a learning project, not audited security software - for real secrets use an established tool.
