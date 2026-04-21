from Crypto.PublicKey import RSA
from Crypto.Cipher import PKCS1_OAEP
import base64
import os

def generate_keys():
    """
    Generates an RSA key pair (2048 bits).
    Saves them to public_key.pem and private_key.pem files.
    Returns the key objects.
    """
    try:
        key = RSA.generate(2048)
        private_key = key.export_key()
        file_out = open("private_key.pem", "wb")
        file_out.write(private_key)
        file_out.close()

        public_key = key.publickey().export_key()
        file_out = open("public_key.pem", "wb")
        file_out.write(public_key)
        file_out.close()

        print("\n[+] RSA Keys successfully generated and saved to 'public_key.pem' and 'private_key.pem'.")
        return public_key.decode('utf-8'), private_key.decode('utf-8')
    except Exception as e:
        print(f"[Error] generating RSA keys: {e}")
        return None, None

def encrypt_rsa(message: str, public_key_str: str):
    """
    Encrypts a message using RSA public key.
    """
    try:
        recipient_key = RSA.import_key(public_key_str)
        cipher_rsa = PKCS1_OAEP.new(recipient_key)
        
        # RSA can only encrypt small pieces of data.
        # 2048-bit key max length for PKCS1_OAEP is 256 bytes - 42 bytes = 214 bytes
        message_bytes = message.encode('utf-8')
        enc_data = cipher_rsa.encrypt(message_bytes)
        return base64.b64encode(enc_data).decode('utf-8')
    except ValueError as e:
        print(f"\n[Error] Message too long for RSA key size or invalid key.")
        return None
    except Exception as e:
        print(f"\n[Error] {e}")
        return None

def decrypt_rsa(ciphertext: str, private_key_str: str):
    """
    Decrypts a message using RSA private key.
    """
    try:
        private_key = RSA.import_key(private_key_str)
        cipher_rsa = PKCS1_OAEP.new(private_key)
        enc_data_bytes = base64.b64decode(ciphertext)
        
        dec_data = cipher_rsa.decrypt(enc_data_bytes)
        return dec_data.decode('utf-8')
    except ValueError as e:
        print(f"\n[Error] Incorrect private key or corrupted ciphertext.")
        return None
    except Exception as e:
        print(f"\n[Error] {e}")
        return None
