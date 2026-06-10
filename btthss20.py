import logging


def display_tickets(tickets):
    if len(tickets) == 0:
        print("Hiện chưa có vé nào trong hệ thống.")
        return
        
    print("\n--- DANH SÁCH VÉ ---")
    print(f"{'Mã Vé':<5} | {'Tên khách hàng':<15} | {'Gía vé':<10} | {'Chỗ ngồi':<10} | {'Trạng thái'}")
    print("-" * 60)
    for t in tickets:
        try:
            # Nếu trạng thái là Cancelled thì thêm chữ [ĐÃ HỦY]
            status_display = t['status']
            if status_display == "Cancelled":
                status_display += " [ĐÃ HỦY]"
                
            seat = f"{t['seat'][0]} - {t['seat'][1]}"
            print(f"{t['ticket_id']:<5} | {t['buyer_name']:<15} | {t['price']:<10} | {seat:<10} | {status_display} ")        
        except KeyError as error:
            print("-" * 60)
            print("Lỗi: Một vé đang bị thiếu dữ liệu, vui lòng kiểm tra lại.")
            logging.error(f"Missing key while displaying ticket: {error}")
            return
        
    print("-" * 60)
    logging.info("User viewed ticket list.")
    
    
def check_id(tickets, ticket_id):
    return next((i for i,t in enumerate(tickets) if t["ticket_id"] == ticket_id),None)

def book_ticket(tickets):
    print("\n--- ĐẶT VÉ MỚI ---")
    ticket_id = input("Nhập mã vé: ").strip().upper()
    
    if check_id(tickets,ticket_id) is not None:
        print(f"Lỗi: Mã vé {ticket_id} đã tồn tại.")
        logging.warning(f"Duplicate ticket ID entered: {ticket_id}")
        return
            
    name = input("Nhập tên khách hàng: ").strip()
    #  nhapa gias ve
    while True:
        try:
            price = float(input("Nhập giá vé: "))
            if price <= 0:
                print("Giá vé phải lớn hơn 0. Vui lòng nhập lại.")
                continue
            break
        except ValueError:
            print("Giá vé phải là số. Vui lòng nhập lại.")
            logging.warning("Invalid price input while booking ticket")

    zone = input("Nhập khu vực ghế: ").strip().upper()
    while True:
        try:
            seat_num = int(input("Nhập số ghế: "))
            break
        except ValueError:
            print("Số ghế phải là số nguyên. Vui lòng nhập lại.")
            
    new_ticket = {
        "ticket_id": ticket_id,
        "buyer_name": name,
        "price": price, 
        "status": "Booked",
        "seat": (zone, seat_num)
    }
    tickets.append(new_ticket)
    print(f"\nThành công: Đã đặt vé {ticket_id} cho khách hàng {name}.")
    logging.info(f"Booked new ticket {ticket_id} for {name}")


def change_seat(tickets):
    print("\n--- ĐỔI CHỖ NGỒI ---")
    ticket_id = input("Nhập mã vé cần đổi chỗ: ").strip().upper()
    
    found_ticket = check_id(tickets,ticket_id)
    if found_ticket is  None:
        print(f"Lỗi: Mã vé {ticket_id} không tồn tại.")
        logging.warning(f" Change seat failed - Ticket {ticket_id} not found:")
        return
    
    new_zone = input("Nhập khu vực ghế mới: ").strip().upper()
    
    while True:
        try:
            new_seat_num = int(input("Nhập số ghế mới: "))
            break
        except ValueError:
            print("Số ghế phải là số nguyên. Vui lòng nhập lại.")
            
    tickets[found_ticket]['seat'] = (new_zone, new_seat_num)
    print(f"\nThành công: Đã đổi chỗ vé {ticket_id} sang {new_zone}-{new_seat_num}.")
    logging.info(f"Seat changed for ticket {ticket_id} to {new_zone}-{new_seat_num}")
    return

def cancel_ticket(tickets):
    print("\n--- HỦY VÉ ---")
    ticket_id = input("Nhập mã vé cần hủy: ").strip().upper()

    found_ticket = check_id(tickets,ticket_id)
    if found_ticket is  None:
        print(f"Lỗi: Mã vé {ticket_id} không tồn tại.")
        logging.warning(f"  Cancel ticket failed - Ticket {ticket_id} not found:")
        return
    
    if tickets[found_ticket]["status"] == "Cancelled":
        print(f"Vé {ticket_id} đã ở trạng thái Cancelled trước đó.")
    else:
        tickets[found_ticket]["status"] = "Cancelled" 
        print(f"\nThành công: Vé {ticket_id} đã được hủy.")
        logging.warning(f"Ticket {ticket_id} has been cancelled.")

def calculate_total_revenue(ticket_list):
    """Hàm phụ trợ tính doanh thu để phục vụ cho cả Unit Test"""
    total = 0.0
    for t in ticket_list:
        try:
            if t['status'] == 'Booked':
                total += t['price']
        except KeyError as e:
            print("\nLỗi: Một vé đang bị thiếu dữ liệu doanh thu.")
            logging.error(f"Missing key while calculating revenue: {e}")
            return 0.0
    return total

def report_revenue(tickets):
    print("\n--- BÁO CÁO DOANH THU ---")
    
    booked_count = 0
    cancelled_count = 0
    for t in tickets:
        if t.get('status') == 'Booked':
            booked_count += 1
        elif t.get('status') == 'Cancelled':
            cancelled_count += 1

    #  tính tổng doanh thu
    revenue = calculate_total_revenue(tickets)
    
    print(f"Tổng số vé đã đặt: {booked_count}")
    print(f"Tổng số vé đã hủy: {cancelled_count}")
    print(f"Tổng doanh thu hợp lệ: {revenue}")
    logging.info(f"Revenue report generated. Total: {revenue}")

def main():
    # 1. Cấu hình Logging 
    logging.basicConfig(
    filename=r'd:\Lập trình Python\Session 20\arena_tickets.log',  
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

    ticket_db = [
        {"ticket_id": "T01", "buyer_name": "Nguyen Van A", "price": 500.0, "status": "Booked", "seat": ("A", 1)},
        {"ticket_id": "T02", "buyer_name": "Tran Thi B", "price": 300.0, "status": "Cancelled", "seat": ("B", 5)},
        {"ticket_id": "T03", "buyer_name": "Le Van C", "price": 500.0, "status": "Booked", "seat": ("A", 2)}
    ]
    while True:
        choice= input("""
            === HỆ THỐNG QUẢN LÝ VÉ RIKKEI ESPORTS ===
            1. Xem danh sách vé đã bán
            2. Đặt vé mới
            3. Đổi chỗ ngồi (Cập nhật vé)
            4. Hủy vé
            5. Báo cáo doanh thu
            6. Thoát chương trình
            ======================================== 
            Chọn chức năng (1-6): """)    

        match choice:
            case '1':
                display_tickets(ticket_db)
            case '2':
                book_ticket(ticket_db)
            case '3':
                change_seat(ticket_db)
            case '4':
                cancel_ticket(ticket_db)
            case '5':
                report_revenue(ticket_db)
            case '6':
                print("Cảm ơn bạn đã sử dụng hệ thống quản lý vé Rikkei Esports. ")
                logging.info("Ticket management system closed.")
                break
            case _:
                print("Lựa chọn không hợp lệ. Vui lòng chọn từ 1 đến 6.")            
if __name__ == "__main__":
    main()