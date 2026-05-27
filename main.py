secret_number = 79
flag = 0

for i in range(5):
    number = int(input(f"Lượt đoán {i+1} - Nhập số của bạn: "))

    if (number == secret_number):
        print("=> Chúc mừng! Bạn đã đoán chính xác mã số may mắn!")
        flag = 1
        break
    elif(number < secret_number):
        print("=> Gợi ý: Số của bạn nhỏ hơn mã số may mắn!")
    else:
        print("=> Gợi ý: Số của bạn lớn hơn mã số may mắn!")

if (flag == 0):
    print("BẠN ĐÃ HẾT LƯỢT CHƠI - CHÚC BẠN MAY MẮN LẦN SAU")
print("--- TRÒ CHƠI KẾT THÚC")