from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad
from base64_util import decode_base64,encode_base64
from config_util import read_key_from_config
# 从加密文本中读取密码
def read_password_from_encrypted_text(key,encrypted_text):
    decoded_data = decode_base64(encrypted_text)
    if len(decoded_data) % 16 != 0:
        raise ValueError(f"Encrypted data length {len(decoded_data)} is not a multiple of 16")
    # 解密的过程：这里我们假设解密文本是已经通过AES加密的
    cipher = AES.new(key, AES.MODE_CBC, iv=key)  # 使用CBC模式进行解密
    decrypted_text = unpad(cipher.decrypt(decode_base64(encrypted_text)), AES.block_size).decode('utf-8')
    return decrypted_text

# 加密一个文本
def encrypt_text(key,text):
    print(key)
    cipher = AES.new(key, AES.MODE_CBC, iv=key)
    encrypted = cipher.encrypt(pad(text.encode('utf-8'), AES.block_size))
    return encode_base64(encrypted)

if __name__ == '__main__':
    key = read_key_from_config()
    text = 'hello world'
    encrypted_text = encrypt_text(key, text)
    print(encrypted_text)
    decrypted_text = read_password_from_encrypted_text(key, encrypted_text)
    print(decrypted_text)