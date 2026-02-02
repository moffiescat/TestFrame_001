class Calculator:
    """简单的计算器类，提供加减乘除功能"""
    def add(self, a, b):
        """加法"""
        return a + b

    def subtract(self, a, b):
        """减法"""
        return a - b

    def multiply(self, a, b):
        """乘法"""
        return a * b

    def divide(self, a, b):
        """除法（处理除零异常）"""
        if b == 0:
            raise ValueError("除数不能为0")
        return a / b