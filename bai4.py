# ===== DỮ LIỆU BAN ĐẦU =====
product_list = [
    {"product_id": "SP001", "product_name": "Áo polo nam", "price": 299000, "quantity": 20, "sold": 5},
    {"product_id": "SP002", "product_name": "Quần kaki nam", "price": 399000, "quantity": 8, "sold": 3},
    {"product_id": "SP003", "product_name": "Váy công sở nữ", "price": 459000, "quantity": 3, "sold": 7}
]


# ===== HÀM HỖ TRỢ =====
def find_product(product_id):
    for p in product_list:
        if p["product_id"] == product_id:
            return p
    return None


def is_positive_number(value):
    try:
        value = int(value)
        return value > 0
    except:
        return False


def get_status(quantity):
    if quantity == 0:
        return "Hết hàng"
    elif quantity <= 5:
        return "Sắp hết hàng"
    else:
        return "Còn hàng"


# ===== MENU =====
while True:
    print("\n===== HỆ THỐNG VẬN HÀNH CỬA HÀNG YODY =====")
    print("1. Hiển thị sản phẩm")
    print("2. Bán sản phẩm")
    print("3. Nhập kho")
    print("4. Báo cáo doanh thu")
    print("5. Thoát")

    try:
        choice = int(input("Chọn: "))
    except:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
        continue

    # ======================
    # 1. HIỂN THỊ
    # ======================
    if choice == 1:
        if not product_list:
            print("Danh sách sản phẩm hiện đang trống.")
        else:
            print("\nDanh sách sản phẩm:")
            for i, p in enumerate(product_list, 1):
                status = get_status(p["quantity"])
                print(f"{i}. Mã SP: {p['product_id']} | Tên: {p['product_name']} | Giá: {p['price']} | Tồn kho: {p['quantity']} | Đã bán: {p['sold']} | Trạng thái: {status}")

    # ======================
    # 2. BÁN
    # ======================
    elif choice == 2:
        product_id = input("Nhập mã sản phẩm: ").strip().upper()
        product = find_product(product_id)

        if not product:
            print("Không tìm thấy sản phẩm cần bán")
            continue

        quantity_input = input("Nhập số lượng mua: ")
        if not is_positive_number(quantity_input):
            print("Số lượng mua không hợp lệ")
            continue

        quantity_buy = int(quantity_input)

        if quantity_buy > product["quantity"]:
            print("Số lượng trong kho không đủ để bán")
            continue

        # cập nhật
        product["quantity"] -= quantity_buy
        product["sold"] += quantity_buy

        total = quantity_buy * product["price"]
        print(f"Bán thành công! Khách cần trả: {total}")

    # ======================
    # 3. NHẬP KHO
    # ======================
    elif choice == 3:
        product_id = input("Nhập mã sản phẩm: ").strip().upper()
        product = find_product(product_id)

        if not product:
            print("Không tìm thấy sản phẩm cần nhập kho")
            continue

        quantity_input = input("Nhập số lượng nhập: ")
        if not is_positive_number(quantity_input):
            print("Số lượng nhập không hợp lệ")
            continue

        product["quantity"] += int(quantity_input)
        print("Nhập kho thành công")

    # ======================
    # 4. DOANH THU
    # ======================
    elif choice == 4:
        total_revenue = 0
        max_sold = 0
        best_product = None

        has_sales = False

        print("\n===== BÁO CÁO DOANH THU =====")

        for p in product_list:
            if p["sold"] > 0:
                has_sales = True

            revenue = p["price"] * p["sold"]
            total_revenue += revenue

            print(f"{p['product_name']} | Đã bán: {p['sold']} | Doanh thu: {revenue}")

            if p["sold"] > max_sold:
                max_sold = p["sold"]
                best_product = p

        if not has_sales:
            print("Chưa có doanh thu phát sinh.")
        else:
            print(f"\nTổng doanh thu: {total_revenue}")
            print(f"Sản phẩm bán chạy nhất: {best_product['product_name']}")

    # ======================
    # 5. THOÁT
    # ======================
    elif choice == 5:
        print("Thoát chương trình.")
        break

    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")