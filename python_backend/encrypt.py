from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
import os
import base64

def pad(data):
    if isinstance(data, str):
        data = data.encode('utf-8')
    pad_len = 16 - len(data) % 16
    return data + bytes([pad_len] * pad_len)

def unpad(data):
    pad_len = data[-1]
    return data[:-pad_len]

# 字符串加密
def aes_encrypt_str(data: str) -> str:
    key = b"cHdsczVpZmRuZmlyYTJrYW1s"  # 使用你原来的密钥
    iv = b"TUQ1aGFzaFNIQTI1"  # 使用你原来的IV
    cipher = AES.new(key, AES.MODE_CBC, iv)
    
    # 加密字符串
    ciphertext = cipher.encrypt(pad(data))
    # 转换为base64以便传输
    return base64.b64encode(ciphertext).decode('utf-8')

# 字符串解密
def aes_decrypt_str(encrypted_str: str) -> str:
    key = b"cHdsczVpZmRuZmlyYTJrYW1s"
    iv = b"TUQ1aGFzaFNIQTI1"
    cipher = AES.new(key, AES.MODE_CBC, iv)
    
    # 解码base64并解密
    ciphertext = base64.b64decode(encrypted_str)
    decrypted = unpad(cipher.decrypt(ciphertext))
    return decrypted.decode('utf-8')

# 文件加密（保留原有功能）
def aes_encrypt_file(key: bytes, in_filename: str, out_filename: str):
    iv = b"TUQ1aGFzaFNIQTI1"
    cipher = AES.new(key, AES.MODE_CBC,iv)
    with open(in_filename, 'rb') as f_in:
        plaintext = f_in.read()

    ciphertext = cipher.encrypt(pad(plaintext))

    with open(out_filename, 'wb') as f_out:
        f_out.write(ciphertext)
    print(f"[+] 加密完成 -> {out_filename}")

# 文件解密（保留原有功能）
def aes_decrypt_file(key: bytes, in_filename: str, out_filename: str):
    with open(in_filename, 'rb') as f_in:
        iv = b"TUQ1aGFzaFNIQTI1"
        ciphertext = f_in.read()
    print(ciphertext.hex())
    cipher = AES.new(key, AES.MODE_CBC, iv)
    plaintext = unpad(cipher.decrypt(ciphertext))
    with open(out_filename, 'wb') as f_out:
        f_out.write(plaintext)
    print(f"[+] 解密完成 -> {out_filename}")

# 测试代码
if __name__ == "__main__":
    # 测试字符串加密
    test_str = "测试123"
    encrypted = aes_encrypt_str(test_str)
    print(f"加密后: {encrypted}")
    decrypted = aes_decrypt_str(encrypted)
    print(f"解密后: {decrypted}")
    
    # 测试文件加密
    key = b"cHdsczVpZmRuZmlyYTJrYW1s"
    if os.path.exists("flag.txt"):
        aes_encrypt_file(key, "flag.txt", "example.enc")
        aes_decrypt_file(key, "example.enc", "example.txt")