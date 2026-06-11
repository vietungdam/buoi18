def hien_thi_don_hang(orders):
    """1. Hàm xử lý hiển thị danh sách đơn hàng dạng bảng."""
    if not orders:
        print("\nDanh sách đơn hàng hiện đang trống!")
        return
    
    print("\n" + "="*70)
    print(f"{'Mã ĐH':<10} | {'Tên Đại Lý':<25} | {'Giá trị (VND)':<15} | {'Trạng thái':<10}")
    print("-" * 70)
    for order in orders:
        print(f"{order['id']:<10} | {order['name']:<25} | {order['price']:<15,d} | {order['status']:<10}")
    print("="*70)


def them_don_hang(orders):
    """2. Hàm xử lý thêm mới đơn hàng."""
    print("\n--- THÊM MỚI ĐƠN HÀNG ---")
    while True:
        ma_dh = input("Nhập mã đơn hàng: ").strip()
        if not ma_dh:
            print("Mã đơn hàng không được để trống. Vui lòng nhập lại!")
            continue
        
        # Kiểm tra trùng mã (Sử dụng list comprehension / any cho gọn)
        if any(order['id'] == ma_dh for order in orders):
            print("ERR-01: Mã đơn hàng đã tồn tại! Hủy thao tác thêm mới.")
            return
        break

    while True:
        ten_dai_ly = input("Nhập tên đại lý: ").strip()
        if not ten_dai_ly:
            print("Tên đại lý không được để trống. Vui lòng nhập lại!")
            continue
        break
    
    while True:
        try:
            gia_tri = int(input("Nhập giá trị đơn hàng (VND): "))
            if gia_tri > 0:
                break
            print("Giá trị đơn hàng phải lớn hơn 0. Vui lòng nhập lại!")
        except ValueError:
            print("Ngoại lệ: Giá trị đơn hàng bắt buộc phải là số nguyên!")

    orders.append({'id': ma_dh, 'name': ten_dai_ly, 'price': gia_tri, 'status': 'Unpaid'})
    print("-> Thêm mới đơn hàng thành công!")


def cap_nhat_trang_thai(orders):
    """3. Hàm xử lý cập nhật trạng thái thanh toán."""
    print("\n--- CẬP NHẬT TRẠNG THÁI THANH TOÁN ---")
    ma_dh = input("Nhập mã đơn hàng cần cập nhật: ").strip()
    
    for order in orders:
        if order['id'] == ma_dh:
            if order['status'] == 'Unpaid':
                order['status'] = 'Paid'
                print(f"-> Cập nhật trạng thái đơn hàng {ma_dh} thành công (Paid)!")
            else:
                print(f"ERR-04: Đơn hàng {ma_dh} đã được thanh toán từ trước!")
            return
            
    print("ERR-03: Không tìm thấy mã đơn hàng!")


def tinh_doanh_thu(orders):
    """4. Hàm xử lý tính toán doanh thu và chiết khấu."""
    tong_doanh_thu = sum(order['price'] for order in orders if order['status'] == 'Paid')
    phan_tram_chiet_khau = 5 if tong_doanh_thu >= 100000000 else 0
    tien_chiet_khau = int(tong_doanh_thu * phan_tram_chiet_khau / 100)
    
    return (tong_doanh_thu, phan_tram_chiet_khau, tien_chiet_khau)


def main():
    """5. Hàm điều phối chính sử dụng Match-Case."""
    orders = [
        {'id': 'HD01', 'name': 'Dai ly Hoang Long', 'price': 45000000, 'status': 'Paid'},
        {'id': 'HD02', 'name': 'Tap hoa Minh Thu', 'price': 15000000, 'status': 'Unpaid'}
    ]
    
    while True:
        print("\n" + "*"*40)
        print("QUẢN LÝ ĐƠN HÀNG - AGENT ORDER")
        print("*"*40)
        print("1. Xem danh sách đơn hàng hiện có")
        print("2. Tạo mới đơn hàng đại lý")
        print("3. Cập nhật trạng thái thanh toán")
        print("4. Tính tổng doanh thu & Chiết khấu")
        print("5. Thoát chương trình")
        print("*"*40)
        
        try:
            lua_chon = int(input("Mời bạn chọn chức năng (1-5): "))
        except ValueError:
            print("Lỗi: Vui lòng chỉ nhập số nguyên từ 1 đến 5!")
            continue
            
        # Sử dụng Match-Case thay thế cho if-elif-else
        match lua_chon:
            case 1:
                hien_thi_don_hang(orders)
            case 2:
                them_don_hang(orders)
            case 3:
                cap_nhat_trang_thai(orders)
            case 4:
                doanh_thu, pt_chiet_khau, tien_ck = tinh_doanh_thu(orders)
                print("\n--- BÁO CÁO DOANH THU ---")
                print(f"Tổng doanh thu (Paid): {doanh_thu:,d} VND")
                print(f"Phần trăm chiết khấu:   {pt_chiet_khau}%")
                print(f"Tiền chiết khấu:       {tien_ck:,d} VND")
            case 5:
                print("\nCảm ơn bạn đã sử dụng hệ thống. Tạm biệt!")
                break
            case _:
                # case _ tương đương với khối else
                print("Lựa chọn không hợp lệ, vui lòng chọn lại!")


if __name__ == "__main__":
    main()