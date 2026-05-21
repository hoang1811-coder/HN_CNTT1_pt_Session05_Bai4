# code triểm khai
# Nhập số lượng chi nhánh
total_branches = int(input("Nhập số lượng chi nhánh: "))

# Duyệt từng chi nhánh
for branch in range(1, total_branches + 1):

    print(f"\nChi nhánh {branch}:")

    # Mỗi chi nhánh có 2 lớp học
    for classroom in range(1, 3):

        # Kiểm tra nhập hợp lệ
        while True:
            students = int(input(f"Nhập số học viên đi học của lớp {classroom}: "))

            # Bẫy dữ liệu âm
            if students < 0:
                print("Số học viên không hợp lệ. Vui lòng nhập lại.")
                continue

            break

        # Bẫy lớp vắng toàn bộ
        if students == 0:
            print("Lớp vắng toàn bộ. Bỏ qua kiểm tra trạng thái.")
            continue

        # Đánh giá trạng thái lớp học
        if students >= 20:
            print(f"Chi nhánh {branch} - Lớp {classroom}: Lớp học ổn định")
        else:
            print(f"Chi nhánh {branch} - Lớp {classroom}: Lớp cần được nhắc nhở theo dõi")