SAMPLE_BOOKS = [
    ["FB001", "Đắc Nhân Tâm", 12, 86000],
    ["FB002", "Nhà Giả Kim", 25, 79000],
    ["FB003", "Tuổi Trẻ Đáng Giá Bao Nhiêu", 8, 90000],
    ["FB004", "Cây Cam Ngọt Của Tôi", 25, 108000],
    ["FB005", "Mắt Biếc", 4, 110000],
]


def make_books():
    books = []
    for item in SAMPLE_BOOKS:
        books.append(item.copy())
    return books


def stock_summary(books):
    total_copies = 0
    total_value = 0
    for book in books:
        total_copies += book[2]
        total_value += book[2] * book[3]
    return len(books), total_copies, total_value


def find_book(books, code):
    clean_code = code.strip().upper()
    for book in books:
        if book[0] == clean_code:
            return book
    return None


def _parse_positive_int(text, error_msg):
    clean_text = str(text).strip()
    if not clean_text.isdigit():
        raise ValueError(error_msg)
    val = int(clean_text)
    if val <= 0:
        raise ValueError(error_msg)
    return val


def restock_book(books, code, qty_text):
    book = find_book(books, code)
    if book is None:
        clean_code = code.strip().upper()
        raise ValueError(f"Mã sách {clean_code} không có trong kho")

    qty = _parse_positive_int(qty_text, "Số lượng phải là số nguyên dương")
    book[2] += qty
    return book


def add_book(books, code, title, price_text, qty_text):
    clean_code = code.strip().upper()
    clean_title = title.strip()

    if clean_code == "":
        raise ValueError("Mã sách không được để trống")

    if find_book(books, clean_code) is not None:
        raise ValueError(f"Mã sách {clean_code} đã tồn tại")

    if clean_title == "":
        raise ValueError("Tên sách không được để trống")

    price = _parse_positive_int(price_text, "Giá bán phải là số nguyên dương")
    qty = _parse_positive_int(qty_text, "Số lượng phải là số nguyên dương")

    new_book = [clean_code, clean_title, qty, price]
    books.append(new_book)
    return new_book


def sell_book(books, code, qty_text):
    clean_code = code.strip().upper()
    book = find_book(books, clean_code)
    if book is None:
        raise ValueError(f"Mã sách {clean_code} không có trong kho")

    qty = _parse_positive_int(qty_text, "Số lượng phải là số nguyên dương")

    if qty > book[2]:
        raise ValueError(f"Không đủ sách: còn {book[2]} cuốn")

    book[2] -= qty
    return book


def top_stocked(books, k=3):
    copy_books = []
    for book in books:
        copy_books.append(book.copy())

    n = len(copy_books)
    for i in range(n):
        for j in range(0, n - i - 1):
            if copy_books[j][2] < copy_books[j + 1][2]:
                temp = copy_books[j]
                copy_books[j] = copy_books[j + 1]
                copy_books[j + 1] = temp

    return copy_books[:k]