from cryptography.fernet import Fernet
import hashlib
import base64
import os

class CryptoManager:
    
    @staticmethod
    def generate_key():
        """生成加密密钥"""
        return Fernet.generate_key()
    
    @staticmethod
    def create_cipher(key):
        """创建加密器"""
        return Fernet(key)
    
    @staticmethod
    def encrypt_message(message, key):
        """加密消息"""
        cipher = CryptoManager.create_cipher(key)
        encrypted_message = cipher.encrypt(message.encode())
        return encrypted_message
    
    @staticmethod
    def decrypt_message(encrypted_message, key):
        """解密消息"""
        cipher = CryptoManager.create_cipher(key)
        decrypted_message = cipher.decrypt(encrypted_message)
        return decrypted_message.decode()
    
    @staticmethod
    def hash_password(password, salt=None):
        """哈希密码（使用盐值）"""
        if salt is None:
            salt = os.urandom(32)
        
        # 创建密码哈希
        key = hashlib.pbkdf2_hmac(
            'sha256',
            password.encode('utf-8'),
            salt,
            100000  # 迭代次数
        )
        
        return salt + key
    
    @staticmethod
    def verify_password(stored_password, provided_password):
        """验证密码"""
        salt = stored_password[:32]
        stored_key = stored_password[32:]
        
        new_key = hashlib.pbkdf2_hmac(
            'sha256',
            provided_password.encode('utf-8'),
            salt,
            100000
        )
        
        return stored_key == new_key
    
    @staticmethod
    def simple_caesar_cipher(text, shift=3, encrypt=True):
        """凯撒密码"""
        result = ""
        
        for char in text:
            if char.isalpha():
                ascii_offset = ord('A') if char.isupper() else ord('a')
                if encrypt:
                    shifted = (ord(char) - ascii_offset + shift) % 26
                else:
                    shifted = (ord(char) - ascii_offset - shift) % 26
                result += chr(shifted + ascii_offset)
            else:
                result += char
        
        return result

# 使用示例
print("=== 对称加密示例 ===")
key = CryptoManager.generate_key()
message = "Secret Message"
encrypted = CryptoManager.encrypt_message(message, key)
decrypted = CryptoManager.decrypt_message(encrypted, key)

print(f"Original: {message}")
print(f"Encrypted: {encrypted}")
print(f"Decrypted: {decrypted}")

print("\n=== 密码哈希示例 ===")
password = "MySecurePassword123"
hashed = CryptoManager.hash_password(password)
print(f"Password: {password}")
print(f"Hashed (with salt): {base64.b64encode(hashed).decode()}")

# 验证密码
is_valid = CryptoManager.verify_password(hashed, "MySecurePassword123")
print(f"Password valid: {is_valid}")

print("\n=== 凯撒密码示例 ===")
text = "Hello World"
encrypted_text = CryptoManager.simple_caesar_cipher(text, shift=3, encrypt=True)
decrypted_text = CryptoManager.simple_caesar_cipher(encrypted_text, shift=3, encrypt=False)
print(f"Original: {text}")
print(f"Encrypted: {encrypted_text}")
print(f"Decrypted: {decrypted_text}")