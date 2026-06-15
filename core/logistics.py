import math

def display_flights(flights):
    print("----- DANH SÁCH CHUYẾN BAY & HẬU CẦN -----")
    for idx, flight in enumerate(flights, 1):
        water_reserve = math.ceil(flight['passengers'] / 10)
        print(f"{idx}. Mã: {flight['flight_id']} | Khởi hành: {flight['depart_time']} | Số khách: {flight['passengers']} | Dự phòng: {water_reserve} thùng nước.")
