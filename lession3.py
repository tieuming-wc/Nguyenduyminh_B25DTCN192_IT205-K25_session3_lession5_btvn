room_count = int(input("Nhập số lượng phòng học: "))
if room_count <= 0:
    print("Số lượng phòng học không hợp lệ")
else:
    for room in range(1, room_count + 1):
        print(f"\n--- Phòng học {room} ---")
        row_count = int(input("Nhập số hàng ghế: "))
        seat_count = int(input("Nhập số ghế mỗi hàng: "))
        if row_count <= 0 or seat_count <= 0:
            print("Dữ liệu phòng học không hợp lệ. Bỏ qua phòng này")
            continue
        if row_count > 10 or seat_count > 10:
            print("Phòng quá lớn. Dừng nhập dữ liệu")
            break
        print("\nSơ đồ chỗ ngồi:")
        for i in range(row_count):
            for j in range(seat_count):
                print("*", end="")
            print()
            
#input: số lg phòng hoc, số hàng ghế, số ghế mỗi hàng
#output: sơ đồ chỗ ngồi của từng phòng học, thông báo
# sử dụng for để duyệt, if-elif-else, continue, break
# luồng: nhập số lượng p, kiểm tra số lượng, mỗi p thì có số hàng, số ghê, kiểm tra, in sơ đồ lớp học

