from datetime import datetime, timedelta

def calculate_eta(flights):
    print("----- TÍNH TOÁN THỜI GIAN HẠ CÁNH (ETA) -----")
    flight_id = input("Nhập mã chuyến bay cần tính: ").strip().upper()
    
    found_flight = None
    for flight in flights:
        if flight['flight_id'] == flight_id:
            found_flight = flight
            break
            
    if not found_flight:
        print(f"Không tìm thấy chuyến bay có mã {flight_id}.")
        return

    depart_time_str = found_flight['depart_time']
    try:
        depart_time_obj = datetime.strptime(depart_time_str, "%Y-%m-%d %H:%M:%S")
        eta_obj = depart_time_obj + timedelta(minutes=found_flight['duration_min'])
        print(f"-> Chuyến bay {flight_id} cất cánh lúc: {depart_time_str}")
        print(f"-> Thời gian hạ cánh dự kiến (ETA): {eta_obj.strftime('%Y-%m-%d %H:%M:%S')}")
    except ValueError:
        print("Lỗi dữ liệu thời gian trong hệ thống.")
