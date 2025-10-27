from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
from Crypto.Util.Padding import pad, unpad
import base64

class AESCipher:
    def __init__(self, key=None):
        """初始化AES加密器，如果没有提供key，则生成一个随机key"""
        self.key = key if key else get_random_bytes(32)  # AES-256需要32字节密钥
        self.block_size = AES.block_size

    def encrypt(self, data: str) -> dict:
        """加密字符串数据"""
        # 生成随机IV
        iv = get_random_bytes(self.block_size)
        cipher = AES.new(self.key, AES.MODE_CBC, iv)
        
        # 将字符串转换为字节并填充
        padded_data = pad(data.encode('utf-8'), self.block_size)
        
        # 加密
        encrypted_data = cipher.encrypt(padded_data)
        
        # 将字节转换为base64字符串
        return {
            'encrypted': base64.b64encode(encrypted_data).decode('utf-8'),
            'iv': base64.b64encode(iv).decode('utf-8')
        }

    def decrypt(self, encrypted_dict: dict) -> str:
        """解密数据
        参数:
            encrypted_dict: 包含 'encrypted' 和 'iv' 的字典
        """
        # 解码base64
        encrypted_data = base64.b64decode(encrypted_dict['encrypted'])
        iv = base64.b64decode(encrypted_dict['iv'])
        
        # 创建解密器
        cipher = AES.new(self.key, AES.MODE_CBC, iv)
        
        # 解密并去除填充
        decrypted_data = unpad(cipher.decrypt(encrypted_data), self.block_size)
        
        # 转换为字符串
        return decrypted_data.decode('utf-8')

# 测试代码
if __name__ == "__main__":
    # 创建加密器实例
    aes = AESCipher()
    
    # 测试加密
    test_data = "测试用户名"
    encrypted = aes.encrypt(test_data)
    print("加密后:", encrypted)
    
    # 测试解密
    decrypted = aes.decrypt(encrypted)
    print("解密后:", decrypted)
    assert test_data == decrypted, "加解密测试失败！"