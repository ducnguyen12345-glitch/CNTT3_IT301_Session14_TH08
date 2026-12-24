"""Chương trình menu dòng lệnh tồn kho Coolmate. Chạy: python main.py"""
from ton_kho import StockV1, StockV2, make_store, parse, switch, benchmark

SIZES = (2000, 4000, 8000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== COOLMATE - TỒN KHO =====")
    print("1. Tra tồn theo mã")
    print("2. Nhập kho")
    print("3. Xuất kho")
    print("4. Chọn giải pháp sổ tồn")
    print("5. Đo so sánh hai giải pháp")
    print("6. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-6; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    store = make_store()

    while True:
        show_menu()

        try:
            choice = input("Chọn chức năng (1-6): ").strip()
        except EOFError:
            break

        match choice:
            case "1":
                sku = input("Mã SKU: ").strip().upper()

                try:
                    quantity = store.stock.qty(sku)
                    print(f"{sku}: tồn {quantity}")
                except ValueError as error:
                    print(f"Lỗi: {error}")

            case "2":
                line = input("Hàng nhập: ")

                try:
                    sku, quantity = parse(line)
                    new_quantity = store.stock.add(sku, quantity)
                    print(f"Đã nhập {quantity} {sku}. Tồn: {new_quantity}")
                except ValueError as error:
                    print(f"Lỗi: {error}")

            case "3":
                line = input("Hàng xuất: ")

                try:
                    sku, quantity = parse(line)
                    new_quantity = store.stock.take(sku, quantity)
                    print(f"Đã xuất {quantity} {sku}. Tồn: {new_quantity}")
                except ValueError as error:
                    print(f"Lỗi: {error}")

            case "4":
                print("1. StockV1 (List)")
                print("2. StockV2 (Hash Table)")

                subchoice = input("Chọn giải pháp (1-2): ").strip()

                match subchoice:
                    case "1":
                        switch(store, StockV1)
                        print(f"Đang dùng giải pháp 1, giữ {store.stock.size()} mã.")

                    case "2":
                        switch(store, StockV2)
                        print(f"Đang dùng giải pháp 2, giữ {store.stock.size()} mã.")

                    case _:
                        print("Lựa chọn không hợp lệ.")

            case "5":
                results = benchmark(SIZES)

                print("n | giải pháp 1 (ms) | giải pháp 2 (ms)")

                for n, time_v1, time_v2 in results:
                    print(f"{n} | {time_v1:.2f} | {time_v2:.2f}")

            case "6":
                print(f"Sổ tồn có {store.stock.size()} mã. Tạm biệt!")
                break

            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.")



if __name__ == "__main__":
    main()
