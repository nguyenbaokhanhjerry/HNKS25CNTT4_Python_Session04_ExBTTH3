max = 0
min = 1000000000

quantity = int(input("Nhập số lượng hóa đơn trong ca: "))

for value in range(1, quantity + 1):
    amount = int(input(f"Nhập giá trị hóa đơn thứ {value}: "))

    if amount > max:
        max = amount

    if amount < min:
        min = amount

print(" --- KẾT QUẢ KIỂM TOÁN CA RIKKEI STORE ---")
print("Hóa đơn có giá trị cao nhất:", max)
print("Hóa đơn có giá trị thấp nhất:", min)