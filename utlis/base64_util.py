import base64


def encode_base64(data):
    # 将输入字符串编码为 utf-8 后进行 base64 编码，并返回 base64 字符串
        # 若传入的是字节串，直接编码；若是字符串，先转字节串
    if isinstance(data, bytes):
        bytes_data = data
    elif isinstance(data, str):
        bytes_data = data.encode('utf-8')
    else:
        raise TypeError("仅支持字符串（str）或字节串（bytes）类型")
    
    base64_bytes = base64.b64encode(bytes_data)
    return base64.b64encode(base64_bytes).decode('utf-8')

def decode_base64(base64_str):
    # 对 base64 编码字符串进行解码并返回字节类型数据
    return base64.b64decode(base64_str)

if __name__ == '__main__':
    # 测试
    data = 'hereIsMyPassword'
    base64_str = encode_base64(data)
    print(base64_str)
    print(decode_base64(base64_str))