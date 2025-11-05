import math
import random


def test():
    print("test123")


# test()

# print(type(test))
# print("test"[2:4])

Tuple = (1, 2, 3)  # 元组，不可修改
List = [1, 2, 3]  # 可修改

# Tuple[0] = 2
List[0] = 2

# print(Tuple, List)

# Set 集合，唯一、无序
setData = {1, 2, 3}
# print(setData)
# print(set("abracadabra"))
# print(hash("a"))

# 使用海象运算符
# if (n := 10) > 5:
#     print(n)

# print(math.modf(2.8))

# print(math.pow(2, 3))

# print(random.choice([1, 2, 3]))
# print(random.uniform(10, 20))

# print("abc" * 2)

"""
这是注释
"""

para_str = """这是一个多行字符串的实例
多行字符串可以使用制表符
TAB ( \t )。
也可以使用换行符 [ \n ]。
"""
# print(para_str)

# print(f"{1+2}")

# print(str.capitalize("abcd"))
# print("abc".center(10, "-"))
