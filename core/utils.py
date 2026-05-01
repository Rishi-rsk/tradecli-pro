import time
import hmac
import hashlib
import urllib.parse

def get_timestamp():
    return int(time.time() * 1000)

def sign_payload(secret, params):
    query_string = urllib.parse.urlencode(params)
    signature = hmac.new(
        secret.encode(),
        query_string.encode(),
        hashlib.sha256
    ).hexdigest()
    return signature

def normalize_input(value):
    return str(value).upper().strip()