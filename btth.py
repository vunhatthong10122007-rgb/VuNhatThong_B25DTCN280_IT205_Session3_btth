while True:
    try:
        so_luong = int(input("Nhập số lượng nhân viên: "))
    except ValueError:
        continue
        
    for i in range(so_luong):
        ten = input("Nhập tên nhân viên: ")
        
        try:
            so_ngay_cong = int(input("Nhập số ngày đi làm: "))
        except ValueError:
            so_ngay_cong = 0
            
        print("\nThông tin nhân viên:")
        print(f"Tên: {ten}")
        print(f"Số ngày đi làm: {so_ngay_cong}")
        
        if so_ngay_cong < 20:
            print("Cần cải thiện chuyên cần")
        else:
            print("Nhân viên chuyên cần tốt")
            
    lua_chon = input("\nBạn có muốn tiếp tục không? (y/n): ").strip().lower()
    if lua_chon == 'n':
        break
    elif lua_chon != 'y':
        break