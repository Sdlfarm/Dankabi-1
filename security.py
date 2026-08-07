import hashlib
from Crypto.Cipher import AES

class VaultSecurity:
    def __init__(self, pin: str):
        # Maida PIN din ya koma 32-byte encryption key ta hanyar SHA-256
        self.key = hashlib.sha256(pin.encode()).digest()

    def encrypt_bytes(self, data: bytes) -> bytes:
        """Saka garkuwa (Encrypt) a kan hotuna, bidiyo, ko saututtuka"""
        cipher = AES.new(self.key, AES.MODE_EAX)
        ciphertext, tag = cipher.encrypt_and_digest(data)
        # Haɗa nonce, tag, da ciphertext waje ɗaya
        return cipher.nonce + tag + ciphertext

    def decrypt_bytes(self, encrypted_data: bytes) -> bytes:
        """Cire garkuwa (Decrypt) idan aka shigar da PIN daidai"""
        try:
            nonce = encrypted_data[:16]
            tag = encrypted_data[16:32]
            ciphertext = encrypted_data[32:]
            cipher = AES.new(self.key, AES.MODE_EAX, nonce=nonce)
            return cipher.decrypt_and_verify(ciphertext, tag)
        except Exception:
            # Idan PIN ba daidai ba ne ko fayil din ya lalace
            return None
