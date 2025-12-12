import pyperclip
from Crypto.Cipher import AES

from utlis.config_util import read_key_from_config
from utlis.crypto_util import encrypt_text, read_password_from_encrypted_text

# AES 密钥（16字节）
key = read_key_from_config()


# 检查剪切板中的内容是否为6位数字
def validate_clipboard():
    clipboard_content = pyperclip.paste()
    if not clipboard_content.isdigit() or len(clipboard_content) != 6:
        print("剪切板内容不是6位数字，请先复制验证码。")
        return False
    return True

# 拼接剪切板内容并加密
def process_clipboard(encrypted_password):
    # 先进行预检，确保剪切板是6位数字
    if not validate_clipboard():
        return

    # 读取剪切板内容
    clipboard_content = pyperclip.paste()

    # 从加密的文本中读取密码
    password = read_password_from_encrypted_text(encrypted_password)

    # 拼接密码与剪切板文本
    combined_text = password + clipboard_content

    # 加密拼接后的文本
    encrypted_combined_text = encrypt_text(combined_text)

    # 将加密后的文本复制到剪切板
    pyperclip.copy(encrypted_combined_text)

    print("加密文本已复制到剪切板")

# 示例：加密的密码（你可以替换为你自己的加密密码文本）
encrypted_password = encrypt_text('my_secret_password')

# 执行处理
process_clipboard(encrypted_password)
