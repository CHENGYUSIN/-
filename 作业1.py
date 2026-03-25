name = "郑毓欣"  
print(f"你好！我是{name}")

import math

def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(math.sqrt(n)) + 1):
        if n % i == 0:
            return False
    return True

def main():
    try:
        low = int(input("请输入下限："))
        high = int(input("请输入上限："))
    except ValueError:
        print("输入无效，请输入整数。")
        return
    if low > high:
        low, high = high, low  

    count = 0 
    for num in range(low, high + 1):
        if is_prime(num):
            print(num, end=" ")
            count += 1
            if count % 10 == 0:
                print()  
    if count % 10 != 0:
        print()
if __name__ == "__main__":
    main()
