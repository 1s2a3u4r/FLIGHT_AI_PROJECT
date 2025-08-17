from Crypto.Cipher import AES
from Crypto.Util.Padding import pad
import base64
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Load key and API key from environment
key = base64.b64decode(os.getenv("AES_KEY"))  # Base64-decoded 256-bit key
api_key = os.getenv("HF_API_KEY").encode()    # Your HuggingFace token

# AES encryption
cipher = AES.new(key, AES.MODE_CBC)
ct_bytes = cipher.encrypt(pad(api_key, AES.block_size))

# Base64-encoded IV and encrypted output
iv = base64.b64encode(cipher.iv).decode('utf-8')
ct = base64.b64encode(ct_bytes).decode('utf-8')

print(f"Encrypted API Key: {ct}")
print(f"IV: {iv}")
