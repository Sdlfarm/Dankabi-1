import base64
import hashlib

class VaultSecurity:
    def __init__(self, pin: str):
        # Maida PIN din ya koma 256-bit key
        self.key = hashlib.sha256(pin.encode('utf-8')).digest()

    def _xor_transform(self, data: bytes) -> bytes:
        """Tsarin garkuwa mai amfani da Stream Cipher na asali a Python"""
        key_len = len(self.key)
        return bytes([b ^ self.key[i % key_len] for i, b in enumerate(data)])

    def encrypt_bytes(self, data: bytes) -> bytes:
        """Garkame bayanai"""
        encrypted = self._xor_transform(data)
        return base64.b64encode(encrypted)

    def decrypt_bytes(self, encrypted_data: bytes) -> bytes:
        """Cire garkuwa"""
        try:
            raw_data = base64.b64decode(encrypted_data)
            return self._xor_transform(raw_data)
        except Exception:
            return None
