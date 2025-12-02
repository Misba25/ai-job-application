# dashboard/utils.py
import os, base64, json, secrets, hashlib
from datetime import datetime, timedelta
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from django.conf import settings
from django.http import HttpResponsePermanentRedirect
os.getenv("AES_KEY_B64")


# ==========================================
#  🔐 AES-256 Encryption / Decryption
# ==========================================

# Load AES-256 key (must be 32 bytes Base64-encoded)
AES_KEY_B64 = os.getenv("AES_KEY_B64", getattr(settings, "AES_KEY_B64", None))
if not AES_KEY_B64:
    raise RuntimeError("Missing AES_KEY_B64 environment variable")
AES_KEY = base64.b64decode(AES_KEY_B64)


def encrypt_data(data: dict) -> bytes:
    """
    AES-256-GCM encryption for sensitive credentials.
    Returns: nonce + ciphertext
    """
    aes = AESGCM(AES_KEY)
    nonce = os.urandom(12)
    plaintext = json.dumps(data).encode()
    ciphertext = aes.encrypt(nonce, plaintext, None)
    return nonce + ciphertext


def decrypt_data(blob: bytes) -> dict:
    """
    AES-256-GCM decryption
    """
    aes = AESGCM(AES_KEY)
    nonce, ct = blob[:12], blob[12:]
    plaintext = aes.decrypt(nonce, ct, None)
    return json.loads(plaintext.decode())


# ==========================================
#  🔑 Persistent Session Token Generator
# ==========================================

def generate_session_token(user_id: int) -> str:
    """
    Creates a persistent, tamper-proof session token.
    Token = HMAC(user_id + timestamp + secret)
    """
    secret = settings.SECRET_KEY.encode()
    timestamp = str(int(datetime.utcnow().timestamp()))
    raw = f"{user_id}:{timestamp}:{secrets.token_hex(8)}"
    hash_part = hashlib.sha256((raw + str(secret)).encode()).hexdigest()
    return f"{raw}:{hash_part}"


# ==========================================
#  🌐 HTTPS Verification Middleware
# ==========================================

class VerifyHTTPSMiddleware:
    """
    Ensures secure HTTPS connections in production.
    Redirects HTTP → HTTPS automatically.
    """

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        if not request.is_secure() and not settings.DEBUG:
            new_url = request.build_absolute_uri(request.get_full_path())
            secure_url = new_url.replace("http://", "https://")
            return HttpResponsePermanentRedirect(secure_url)
        return self.get_response(request)
