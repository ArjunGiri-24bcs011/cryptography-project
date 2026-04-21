import hashlib

def generate_sha256(text: str):
    """
    Generates a SHA-256 hash for the given text.
    Returns the hexadecimal representation of the hash.
    """
    try:
        # Create a new sha256 hash object
        sha_signature = hashlib.sha256(text.encode('utf-8')).hexdigest()
        return sha_signature
    except Exception as e:
        print(f"Error during SHA-256 generation: {e}")
        return None
