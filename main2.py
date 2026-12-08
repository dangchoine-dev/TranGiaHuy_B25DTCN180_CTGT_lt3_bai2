from kho_sach import (
    make_books,
    stock_summary,
    find_book,
    restock_book,
    add_book,
    sell_book,
    top_stocked,
)


def format_money(amount):
    return f"{amount:,}".replace(",", ".") + "đ"


def print_menu():
    print("===== FAHASA NGUYỄN HUỆ - QUẢN LÝ KHO SÁCH =====")
    print("1. Xem kho sách")
    print("2. Nhập sách")
    print("3. Bán sách")
    print("4. Top 3 sách tồn nhiều nhất")
    print("5. Thoát")


def main():
    books = make_books()

    while True:
        print_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            i = 1
            for book in books:
                money_str = format_money(book[3])
                print(f"{i}. {book[0]} | {book[1]} | tồn {book[2]} | {money_str}")
                i += 1
            count, total_copies, total_value = stock_summary(books)
            print(f"Tổng: {count} đầu sách, {total_copies} cuốn, trị giá {format_money(total_value)}")

        elif choice == "2":
            code = input("Mã sách: ")
            clean_code = code.strip().upper()
            existing = find_book(books, clean_code)

            if existing is not None:
                print(f"Mã đã có: {existing[1]} (tồn {existing[2]}).")
                qty_text = input("Số lượng nhập thêm: ")
                try:
                    updated = restock_book(books, clean_code, qty_text)
                    print(f"Đã cộng thêm sách. Tồn mới: {updated[2]}.")
                except ValueError as e:
                    print(f"Lỗi: {e}")
            else:
                if clean_code == "":
                    print("Lỗi: Mã sách không được để trống")
                else:
                    title = input("Tên sách: ")
                    price_text = input("Giá bán (đồng): ")
                    qty_text = input("Số lượng nhập: ")
                    try:
                        new_book = add_book(books, clean_code, title, price_text, qty_text)
                        print(f"Đã thêm sách mới {new_book[0]}. Kho có {len(books)} đầu sách.")
                    except ValueError as e:
                        print(f"Lỗi: {e}")

        elif choice == "3":
            code = input("Mã sách: ")
            qty_text = input("Số lượng bán: ")
            try:
                updated = sell_book(books, code, qty_text)
                print(f"Đã bán sách {updated[0]}. Còn lại: {updated[2]} cuốn.")
            except ValueError as e:
                print(f"Lỗi: {e}")

        elif choice == "4":
            print("Top 3 sách tồn nhiều nhất:")
            top_books = top_stocked(books, 3)
            i = 1
            for book in top_books:
                money_str = format_money(book[3])
                print(f"{i}. {book[0]} | {book[1]} | tồn {book[2]} | {money_str}")
                i += 1

        elif choice == "5":
            print("Đã đóng sổ kho. Hẹn gặp lại!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")

        print()


if __name__ == "__main__":
    main()