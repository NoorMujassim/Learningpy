# # casting in python.
# a = 1
# print(type(a))
# b = "1"
# #print(a+b)

# c = int(b)
# print(a+c)
# print(type(c))
# print(a+int(b))

# name = "madhav"
# newname = int(name)
# # print(newname) # it will give error because string cannot be converted to integer.
# mynum = 26
# mynum2 = str(mynum)
# print(type(mynum2))
# # all numeric values can be concverted to string and all string value cannot changed to numeric values.
# print("my age is " + mynum2) 
# # all integer values are float values but all float values are not integer values.
# f = 22.56
# print(type(f))
# print(type(int(f)))
# print(int(f)) # it will remove the decimal part and give only integer part.
# int1 = 26
# print(type(float(int1)))

#implicit type casting.

# bar1 = 10 # integer
# bar2 = 20.5 # float

# bar3 = bar1 + bar2 # integer + float = float
# print(bar3)
# print(type(bar3))
# # in implicit type casting python automatically convert integer to float when we add integer and float to avoid data loss and erros.
# bar4 = 10.5 # float
# bar5 = 20 # integer
# bar6 = bar4 + bar5 # float + integer = float
# print(bar6)
# print(type(bar6))

#explicit type casting.
# int_num = 101
# str_num = str(int_num) # converting integer to string
# print(type(str_num))
# print("str_num")

# a0 = bool(0)
# print(a0)
# print(type(a0))

a1 = bool(1)
print(a1)
print(type(a1))
