danh_sach_xe = []
id_tu_dong = 1
print("========================================")
print("     HỆ THỐNG QUẢN LÝ BÃI ĐỖ XE OTO      ")
print("========================================")

while True:
    print("""========================================
     HỆ THỐNG QUẢN LÝ BÃI ĐỖ XE OTO      
========================================""")
    print("1. Xe vào bãi (Check-in)")
    print("2. Xem danh sách xe trong bãi")
    print("3. Tìm kiếm xe theo biển số")
    print("4. Xe ra bãi & Tính tiền (Check-out)")
    print("5. Thoát chương trình")
    try:
        choice = int(input("Mời bạn chọn chức năng (1-5): "))
    except ValueError:
        print("ERR-01: Vui lòng nhập một số nguyên từ 1 đến 5!")
        continue 
    match choice:
        case 1:
            print("\n--- CHỨC NĂNG 1: XE VÀO BÃI ---")
            while True:
                bien_so = input("Nhập biển số xe: ").strip()
                if bien_so == "":
                    print("Lỗi: Biển số xe không được để trống!")
                    continue
                    
                da_co_xe_nay = False
                for xe in danh_sach_xe:
                    if xe["bien_so"] == bien_so:
                        da_co_xe_nay = True
                        break 
                
                if da_co_xe_nay == True:
                    print("Lỗi: Biển số xe này đã tồn tại trong bãi!")
                else:
                    break 
            
            while True:
                try:
                    loai_xe_so = int(input("Nhập loại xe (1: Xe máy, 2: Ô tô): "))
                    if loai_xe_so == 1:
                        loai_xe = "Xe máy"
                        break
                    elif loai_xe_so == 2:
                        loai_xe = "Ô tô"
                        break
                    else:
                        print("Lỗi: Bạn chỉ được chọn số 1 hoặc số 2!")
                except ValueError:
                    print("Lỗi: Vui lòng nhập số nguyên 1 hoặc 2!")
                    
            while True:
                try:
                    gio_vao = int(input("Nhập giờ xe vào bãi (0-23): "))
                    if 0 <= gio_vao <= 23:
                        break
                    else:
                        print("Lỗi: Giờ vào bãi phải nằm trong khoảng từ 0 đến 23!")
                except ValueError:
                    print("Lỗi: Giờ vào phải là một số nguyên!")
                    
            xe_moi = {
                "id": id_tu_dong,
                "bien_so": bien_so,
                "loai_xe": loai_xe,
                "gio_vao": gio_vao
            }
            danh_sach_xe.append(xe_moi)
            print(f"Thành công: Đã đăng ký xe {bien_so} vào bãi với mã ID là {id_tu_dong}.")
            id_tu_dong = id_tu_dong + 1

        case 2:
            print("\n--- CHỨC NĂNG 2: DANH SÁCH XE TRONG BÃI ---")
            if len(danh_sach_xe) == 0:
                print("ERR-02: Hiện tại bãi xe trống, không có xe nào!")
            else:
                print(f"{'Mã ID':<7} | {'Biển số':<15} | {'Loại xe':<10} | {'Giờ vào':<8}")
                print("-" * 50)
                for xe in danh_sach_xe:
                    print(f"{xe['id']:<7} | {xe['bien_so']:<15} | {xe['loai_xe']:<10} | {xe['gio_vao']:<8}")
        case 3:
            print("\n--- CHỨC NĂNG 3: TÌM KIẾM XE ---")
            can_tim = input("Nhập chính xác biển số xe cần tìm: ").strip()
            xe_tim_thay = None 
            for xe in danh_sach_xe:
                if xe["bien_so"] == can_tim:
                    xe_tim_thay = xe 
                    break 
                    
            if xe_tim_thay != None:
                print("Kết quả tìm thấy thông tin xe:")
                print(xe_tim_thay)
            else:
                print("ERR-04: Không tìm thấy xe nào có biển số vừa nhập!")
        case 4:
            print("\n--- CHỨC NĂNG 4: XE RA BÃI & TÍNH TIỀN ---")
            xe_ra = input("Nhập biển số xe muốn lấy ra khỏi bãi: ").strip()
            xe_can_xoa = None
            for xe in danh_sach_xe:
                if xe["bien_so"] == xe_ra:
                    xe_can_xoa = xe
                    break
            if xe_can_xoa == None:
                print("ERR-04: Thao tác thất bại. Không tìm thấy xe này trong bãi!")
            else:
                while True:
                    try:
                        gio_ra = int(input(f"Nhập giờ ra (Giờ vào của xe này là {xe_can_xoa['gio_vao']}): "))
                        if gio_ra < 0 or gio_ra > 23:
                            print("Lỗi: Giờ ra phải nằm trong khoảng từ 0 đến 23!")
                            continue
                        if gio_ra < xe_can_xoa["gio_vao"]:
                            print("Lỗi: Giờ ra không được nhỏ hơn giờ vào. Vui lòng nhập lại!")
                            continue
                        else:
                            break 
                    except ValueError:
                        print("Lỗi: Giờ ra phải là một số nguyên!")
                
                so_gio_gui = gio_ra - xe_can_xoa["gio_vao"]
                if so_gio_gui == 0:
                    so_gio_gui = 1 
                    
                if xe_can_xoa["loai_xe"] == "Xe máy":
                    tien_phai_tra = so_gio_gui * 5000  
                else:
                    tien_phai_tra = so_gio_gui * 20000 
                    
                print(f"Thành công: Xe {xe_can_xoa['bien_so']} đã gửi {so_gio_gui} giờ. Tổng số tiền: {tien_phai_tra:,} VNĐ.")
                danh_sach_xe.remove(xe_can_xoa)
        case 5:
            print("\nCảm ơn bạn đã sử dụng phần mềm. Hẹn gặp lại!")
            break 
        case _:
            print("ERR-01: Số bạn chọn không nằm trong menu (1-5). Vui lòng chọn lại!")