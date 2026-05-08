name = "admin"
age = 18
height = 1.75
is_learning = True

print("姓名:", name)
print("年龄:", age)
print("身高:", height)
print("正在学习 Python:", is_learning)

print("name 的类型:", type(name))
print("age 的类型:", type(age))
print("height 的类型:", type(height))
print("is_learning 的类型:", type(is_learning))

print("大家好，我叫", name, "今年", age, "岁，身高", height, "米。")
print(f"大家好，我叫{name}，今年{age}岁，身高{height}米。")

next_year_age = age + 1
print(f"明年我将会是{next_year_age}岁。")

print(f"我正在学习 Python 吗？{is_learning}")
