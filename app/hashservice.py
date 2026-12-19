import hashlib
import base64

def generate_short_code(long_url):
    hash_value = hashlib.sha256(long_url.encode()).digest()
    short_code = base64.urlsafe_b64encode(hash_value).decode()[:6]
    return short_code