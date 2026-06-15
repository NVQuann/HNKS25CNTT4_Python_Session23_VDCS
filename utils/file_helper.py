import os

def init_system_folder():
    print("----- KHỞI TẠO THƯ MỤC HỆ THỐNG -----")
    folder_name = "aviation_logs"
    if not os.path.exists(folder_name):
        print(f"[SYSTEM] Thư mục '{folder_name}' chưa tồn tại. Đang tiến hành khởi tạo...")
        try:
            os.mkdir(folder_name)
            print("[SYSTEM] Tạo thư mục thành công!")
        except Exception as e:
            print(f"Lỗi khi tạo thư mục: {e}")
    else:
        print("Thư mục đã tồn tại, bỏ qua bước khởi tạo")
