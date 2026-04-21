# Cryptography Project

This project demonstrates the implementation of three major cryptography algorithms: **AES**, **RSA**, and **SHA-256**. It provides a simple, menu-driven command-line interface for educational purposes.

## Concepts Explained

### Symmetric Encryption
Symmetric encryption uses the **same key** for both encryption and decryption. Both the sender and the receiver must share this secret key. 
- **Algorithm used here**: AES (Advanced Encryption Standard), specifically AES-256 in CBC mode.
- **Use case**: Fast encryption of large amounts of data (like files or database columns).

### Asymmetric Encryption
Asymmetric encryption uses a **pair of mathematically related keys**: a Public Key and a Private Key. Data encrypted with one can only be decrypted by the other.
- **Algorithm used here**: RSA (Rivest–Shamir–Adleman).
- **Use case**: Secure key exchange, digital signatures, where you can share the public key openly while keeping the private key secret.

### Hashing
Hashing is a **one-way mathematical operation** that converts data of any size into a fixed-size string of characters, which typically appears random. It cannot be "decrypted" back to the original data.
- **Algorithm used here**: SHA-256 (Secure Hash Algorithm 256-bit).
- **Use case**: Password storage, verifying file integrity (creating checksums).

## Project Structure
```
cryptography-project/
│
├── main.py              # The main entry point containing the CLI menu
├── aes_module.py        # Implementation of AES encryption and decryption
├── rsa_module.py        # Implementation of RSA public/private key gen and encryption
├── sha_module.py        # Implementation of SHA-256 hashing
├── requirements.txt     # Required Python packages
└── README.md            # Project documentation
```
(Note: `public_key.pem` and `private_key.pem` will be generated dynamically upon running RSA functions.)

## Prerequisites
- Python 3.7+

## Installation Steps
1. Navigate to the project directory:
   ```bash
   cd cryptography-project
   ```

2. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Run the application:
   ```bash
   python main.py
   ```

## Sample Input / Output

```
===== Cryptography Project =====
1. AES Encryption / Decryption
2. RSA Encryption / Decryption
3. SHA-256 Hashing
4. Exit
================================

Enter your choice: 1

--- AES Encryption / Decryption ---
Enter message: Hello World
Enter key: mysecretkey123

Encrypted Text: q52A/r2L...
IV: bG8zYmE...
Decrypted Text: Hello World
```

*For SHA-256:*
```
--- SHA-256 Hashing ---
Enter a password or text: SecurePassword123

Original Text: SecurePassword123
SHA-256 Hash: 8b0e8c8...

[!] Demonstration: A small change produces a completely different hash.
Altered Text: SecurePassword1231
Altered SHA-256 Hash: e3b0c44...
```
