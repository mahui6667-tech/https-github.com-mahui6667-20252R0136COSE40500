import re

class TokenType:
    KEYWORD = 'KEYWORD'
    IDENTIFIER = 'IDENTIFIER'
    NUMBER = 'NUMBER'
    OPERATOR = 'OPERATOR'
    DELIMITER = 'DELIMITER'
    STRING = 'STRING'
    COMMENT = 'COMMENT'
    EOF = 'EOF'

class Token:
    def __init__(self, type, value, line, column):
        self.type = type
        self.value = value
        self.line = line
        self.column = column
    
    def __str__(self):
        return f"Token({self.type}, '{self.value}', line={self.line}, col={self.column})"

class Lexer:
    def __init__(self, source_code):
        self.source_code = source_code
        self.position = 0
        self.line = 1
        self.column = 1
        self.current_char = self.source_code[self.position] if source_code else None
        
        # 关键字列表
        self.keywords = {
            'if', 'else', 'while', 'for', 'return',
            'int', 'float', 'string', 'bool', 'true', 'false',
            'function', 'var', 'let', 'const'
        }
        
        # 运算符
        self.operators = {
            '+', '-', '*', '/', '=', '==', '!=', '<', '>', '<=', '>=',
            '&&', '||', '!', '+=', '-=', '*=', '/=', '++', '--'
        }
        
        # 分隔符
        self.delimiters = {'(', ')', '{', '}', '[', ']', ';', ',', ':', '.'}
    
    def advance(self):
        """移动到下一个字符"""
        if self.current_char == '\n':
            self.line += 1
            self.column = 0
        
        self.position += 1
        self.column += 1
        
        if self.position < len(self.source_code):
            self.current_char = self.source_code[self.position]
        else:
            self.current_char = None
    
    def skip_whitespace(self):
        """跳过空白字符"""
        while self.current_char is not None and self.current_char.isspace():
            self.advance()
    
    def skip_comment(self):
        """跳过注释"""
        if self.current_char == '/' and self.peek() == '/':
            # 单行注释
            while self.current_char is not None and self.current_char != '\n':
                self.advance()
            self.advance()  # 跳过换行符
        elif self.current_char == '/' and self.peek() == '*':
            # 多行注释
            self.advance()
            self.advance()
            while self.current_char is not None:
                if self.current_char == '*' and self.peek() == '/':
                    self.advance()
                    self.advance()
                    break
                self.advance()
    
    def peek(self):
        """查看下一个字符"""
        peek_pos = self.position + 1
        if peek_pos < len(self.source_code):
            return self.source_code[peek_pos]
        return None
    
    def get_number(self):
        """提取数字"""
        result = ''
        start_column = self.column
        
        while self.current_char is not None and (self.current_char.isdigit() or self.current_char == '.'):
            result += self.current_char
            self.advance()
        
        # 检查是否为浮点数
        if '.' in result:
            return Token(TokenType.NUMBER, float(result), self.line, start_column)
        else:
            return Token(TokenType.NUMBER, int(result), self.line, start_column)
    
    def get_identifier(self):
        """提取标识符或关键字"""
        result = ''
        start_column = self.column
        
        while self.current_char is not None and (self.current_char.isalnum() or self.current_char == '_'):
            result += self.current_char
            self.advance()
        
        if result in self.keywords:
            return Token(TokenType.KEYWORD, result, self.line, start_column)
        else:
            return Token(TokenType.IDENTIFIER, result, self.line, start_column)
    
    def get_string(self):
        """提取字符串"""
        result = ''
        start_column = self.column
        self.advance()  # 跳过起始引号
        
        while self.current_char is not None and self.current_char != '"':
            result += self.current_char
            self.advance()
        
        self.advance()  # 跳过结束引号
        return Token(TokenType.STRING, result, self.line, start_column)
    
    def get_next_token(self):
        """获取下一个token"""
        while self.current_char is not None:
            
            # 跳过空白字符
            if self.current_char.isspace():
                self.skip_whitespace()
                continue
            
            # 检查注释
            if self.current_char == '/' and self.peek() in ('/', '*'):
                self.skip_comment()
                continue
            
            # 字符串
            if self.current_char == '"':
                return self.get_string()
            
            # 数字
            if self.current_char.isdigit():
                return self.get_number()
            
            # 标识符或关键字
            if self.current_char.isalpha() or self.current_char == '_':
                return self.get_identifier()
            
            # 运算符
            if self.current_char in self.operators:
                start_column = self.column
                char = self.current_char
                self.advance()
                
                # 检查双字符运算符
                if char + (self.current_char or '') in self.operators:
                    op = char + self.current_char
                    self.advance()
                    return Token(TokenType.OPERATOR, op, self.line, start_column)
                
                return Token(TokenType.OPERATOR, char, self.line, start_column)
            
            # 分隔符
            if self.current_char in self.delimiters:
                start_column = self.column
                char = self.current_char
                self.advance()
                return Token(TokenType.DELIMITER, char, self.line, start_column)
            
            # 未知字符
            raise Exception(f"Unknown character '{self.current_char}' at line {self.line}, column {self.column}")
        
        return Token(TokenType.EOF, None, self.line, self.column)
    
    def tokenize(self):
        """将源代码转换为token列表"""
        tokens = []
        while True:
            token = self.get_next_token()
            tokens.append(token)
            if token.type == TokenType.EOF:
                break
        return tokens

# 使用示例
source_code = """
// This is a simple program
function calculateSum(a, b) {
    var result = a + b;
    if (result > 100) {
        return "Large number: " + result;
    }
    return result;
}

let x = 42;
let y = 3.14;
"""

lexer = Lexer(source_code)
tokens = lexer.tokenize()

print("Tokenized output:")
for token in tokens:
    if token.type != TokenType.COMMENT:  # 跳过注释token
        print(token)