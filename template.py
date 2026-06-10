import sys

a=float(input("请输入身高(单位：米)"))#a=hight
b=int(input("请输入体重（单位:千克)"))#b=weight

if a<=0:
    print("这是错误的")
    sys.exit()
if b<=0:
    print("这是错误的")
    sys.exit()

bmi=int(b/a**2)
print(f"{"您的bmi指数为"}{bmi}")

if bmi<18:
    print("健康状态为：偏瘦")
elif  18<=bmi<23:
    print("健康状态为：正常")
elif 23<=bmi<27:
    print("健康状态为:超重")
else:
    print("健康状态为肥胖")

print(f"{"感谢使用"}){"制作人:DYEr"}")
