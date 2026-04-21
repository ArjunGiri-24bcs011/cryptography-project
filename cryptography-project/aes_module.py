from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad
from Crypto.Random import get_random_bytes
import base64
import hashlib

def get_aes_key(user_key_string):
    """
    Ensure the key is exactly 32 bytes (256 bits) for AES-256.
    We hash the user string using SHA-256 to generate a consistent 32-byte key.
    """
    return hashlib.sha256(user_key_string.encode('utf-8')).digest()

def encrypt_aes(message: str, key: str):
    """
    Encrypts a message using AES-256 in CBC mode.
    Returns the base64 encoded ciphertext and IV.
    """
    try:
        aes_key = get_aes_key(key)
        iv = get_random_bytes(AES.block_size)
        cipher = AES.new(aes_key, AES.MODE_CBC, iv)
        padded_message = pad(message.encode('utf-8'), AES.block_size)
        ciphertext_bytes = cipher.encrypt(padded_message)
        
        # We need to return both ciphertext and iv so the user can decrypt.
        # Often the IV is prepended to the ciphertext, but we'll return them separately
        # here to fulfill the requirement of displaying the IV explicitly.
        
        return base64.b64encode(ciphertext_bytes).decode('utf-8'), base64.b64encode(iv).decode('utf-8')
    except Exception as e:
        print(f"Error during AES encryption: {e}")
        return None, None

def decrypt_aes(ciphertext: str, key: str, iv: str):
    """
    Decrypts an AES-CBC encrypted message given the ciphertext, key, and IV.
    Returns the plaintext message.
    """
    try:
        aes_key = get_aes_key(key)
        iv_bytes = base64.b64decode(iv)
        ciphertext_bytes = base64.b64decode(ciphertext)
        
        cipher = AES.new(aes_key, AES.MODE_CBC, iv_bytes)
        decrypted_padded_bytes = cipher.decrypt(ciphertext_bytes)
        unpadded_message = unpad(decrypted_padded_bytes, AES.block_size)
        
        return unpadded_message.decode('utf-8')
    except ValueError as e:
        print(f"Error during AES decryption: Invalid key, corrupted data, or incorrect padding. ({e})")
        return None
    except Exception as e:
        print(f"Error during AES decryption: {e}")
        return None
