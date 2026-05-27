num = 60
total_play = 5
flag = False

for i in range (1,6):
    choice = int(input(f"Lượt đoán {i} - Nhập số của bạn: "))
    remaining_choice = total_play - i
    if choice == num:
        flag = True
        break
    else:
        if choice > num:
            print ("==> Gợi ý: Số của bạn lớn hơn mã số may mắn")
        else:
            print ("==> Gợi ý: Số của bạn nhỏ hơn mã số may mắn")

        if remaining_choice == 1:
            print ("Bạn chỉ còn 1 lượt chơi")

if flag == True:
    print ("Chúc mừng! Bạn đã đoán chính xác mã số may mắn!")
else:
    print ("Bạn đã hết lượt chơi")
print ("--- TRÒ CHƠI KẾT THÚC ---")