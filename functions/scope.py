x = 10             # global

def show():
    x = 5          # local
    print(x)       # 5

show()
print(x)           # 10