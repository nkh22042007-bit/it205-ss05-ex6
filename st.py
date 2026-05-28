
while True:
    while True:
        print("===== MENU =====")
        print("1. Nhập dữ liệu và xem báo cáo thống kê")
        print("2. Xem hướng dẫn sử dụng")
        print("3. Thoát chương trình")
        choice = int(input("Mời chọn chương trình: "))
        if choice < 1 or choice > 3: 
            print("Lựa chọn không hợp lệ!!")
            continue
        break
    match choice:
        case 1:
            branches = int(input("Số lượng chi nhánh: "))
            rooms = int(input('Số lớp học của từng chi nhánh: '))
            for i in range(1,branches + 1):
                print(f"Chi nhánh {i}")
                for j in range(1, rooms + 1):
                    while True:
                        students = int(input(f"Số học viên của lớp {j}: "))
                        if students < 0:
                            print("Số học viên của một lớp không thể là số âm.")
                            continue
                        elif students < 10:
                            print("Không được lớp nào dưới 10 học viên")
                            continue
                        else:
                            print(f"Số học viên của chi nhánh {i} lớp {j} là: {students}.")
                        break        
        case 2:
            print("Quy tắc thống kê: \n- Phòng có dữ liệu âm sẽ bị bỏ qua\n- Tổng số ghế = số hàng * số ghế mỗi hàng\n- Hệ thống sẽ thống kê tổng số ghế của tất cả phòng hợp lệ")
        case 3:
            break