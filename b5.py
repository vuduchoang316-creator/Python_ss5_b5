choice = ""
while choice != 3:
    choice = int(input(
        " ==== Menu ==== \n 1. Nhập dữ liệu và xen báo cáo\n 2.Xem hướng dẫn sử dụng\n 3. Thoát\n Lựa chọn : "))
    match choice:
        case 1:
            check_student = ""
            branch_count = int(input("Nhập số lượng chi nhánh: "))
            for branch in range(1,branch_count + 1):
                class_count = int(input(f"Nhập số lượng lớp học của chi nhanh {branch}: "))
                total_student = 0
                message = ""
                count = 0 
                for room in range(1,class_count + 1):
                    student = int(input(f"Số lượng học viên  lớp {room}: "))
                    while student < 0:
                        print("Số học viên của một lớp không thể là số âm")
                        student = int(input("Số lượng học viên từng lớp: "))
                    if student < 10:
                        count += 1 
                        check_student += f"lớp {room} "

                    total_student += student
                if count == 0:
                    message = "Thông báo không có lớp nào có sĩ số nhỏ hơn 10 học viên"
                
                print(f"Tổng số học viên của chi nhánh {branch}: {total_student}")
                print(f"Danh sách số lớp có học viên < 10 : {check_student}")
                print(message)
                print(count)
                print()
        case 2:
            print("Nhập đầy đủ các thông và sau khi nhập xong thông báo sẽ hiện và xem được ")
        case 3:
            print("Chương trình kết thúc.")
            break
        case _:
            print("Lựa chọn không hợp lệ vui lòng nhập lại.")
        