"""Chương trình menu dòng lệnh hàng đợi thanh toán MoMo. Chạy: python main.py"""
from thanh_toan import make_queue, money, submit, process, bench_drain, memory_report

SIZES = (20000, 40000, 80000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== MOMO - HÀNG ĐỢI THANH TOÁN =====")
    print("1. Xem hàng đợi")
    print("2. Gửi yêu cầu")
    print("3. Xử lý yêu cầu")
    print("4. Đo ba cách cài hàng đợi")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    queue = make_queue()
    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
        except EOFError:
            print("MoMo cảm ơn bạn!")
            return

        if choice == "1":
            for request_id, phone, amount in queue.requests:
                print(f"{request_id} | {phone} | {money(amount)}")
            print(f"Đang chờ: {len(queue.requests)} yêu cầu")
        elif choice == "2":
            try:
                phone = input("Số điện thoại: ")
                amount = input("Số tiền: ")
            except EOFError:
                print("MoMo cảm ơn bạn!")
                return
            try:
                request_id, _, value = submit(queue, phone, amount)
                print(f"Đã nhận {request_id}: {money(value)}.")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "3":
            try:
                count = input("Số yêu cầu cần xử lý: ")
            except EOFError:
                print("MoMo cảm ơn bạn!")
                return
            try:
                completed = process(queue, count)
                for request_id, _, amount in completed:
                    print(f"Đã xử lý {request_id}: {money(amount)}")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "4":
            print("n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms)")
            for size, list_ms, linked_ms, deque_ms in bench_drain(SIZES):
                print(f"{size} | {list_ms:.1f} | {linked_ms:.1f} | {deque_ms:.1f}")
            list_size, deque_size = memory_report(SIZES[-1])
            print(f"{SIZES[-1]} phần tử: list {list_size} byte, deque {deque_size} byte")
        elif choice == "5":
            print("MoMo cảm ơn bạn!")
            return
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
