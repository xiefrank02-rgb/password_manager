import configparser
from base64_util import decode_base64

def read_key_from_config(file_path='./config/config.ini'):
    config = configparser.ConfigParser()
    config.read(file_path)
    # 获取并解码 base64 编码的密钥
    key_base64 = config.get('encryption', 'key')
    key = decode_base64(key_base64)

    return key
if __name__ == '__main__':
    print(read_key_from_config())