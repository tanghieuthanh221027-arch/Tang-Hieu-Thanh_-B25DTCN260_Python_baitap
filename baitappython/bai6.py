a = int(input("Nhap a: "))
b = int(input("Nhap b: "))

print("Cac so nguyen to trong khoang [a, b] la:")

for num in range(a, b + 1):
    if num > 1:
        is_prime = True

        for i in range(2, int(num ** 0.5) + 1):
            if num % i == 0:
                is_prime = False
                break

        if is_prime:
            print(num)