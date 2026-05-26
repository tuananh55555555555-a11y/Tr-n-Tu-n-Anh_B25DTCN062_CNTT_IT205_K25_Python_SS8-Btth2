shop_name = ""
product_name = ""
product_description = ""
category = ""
keyword_list = []
discount_code_list = []

while True:
    print("\n+================================================+")
    print("|   HỆ THỐNG KIỂM DUYỆT NỘI DUNG SẢN PHẨM        |")
    print("+================================================+")
    print("|   1. Nhập và phân tích sản phẩm                |")
    print("|   2. Chuẩn hóa tên shop                        |")
    print("|   3. Kiểm tra mã giảm giá hợp lệ               |")
    print("|   4. Tìm kiếm và thay thế từ khóa              |")
    print("|   5. Thoát chương trình                        |")
    print("+================================================+")

    # input: nhập lựa chọn menu
    choice = input("Mời bạn chọn chức năng (1-5): ").strip()

    if not choice.isdigit():
        print("Lựa chọn không hợp lệ")
        continue

    choice = int(choice)

    if choice < 1 or choice > 5:
        print("Lựa chọn không hợp lệ")
        continue

    if choice == 1:

        # input: nhập tên shop
        shop_name = input("Nhập tên shop: ").strip()

        if shop_name == "":
            print("Tên shop không được bỏ trống")
            continue

        # input: nhập tên sản phẩm
        product_name = input("Nhập tên sản phẩm: ").strip().title()

        # input: nhập mô tả sản phẩm
        product_description = input("Nhập mô tả sản phẩm: ").strip()

        if product_description == "":
            print("Mô tả sản phẩm không được rỗng")
            continue

        # input: nhập danh mục sản phẩm
        category = input("Nhập danh mục sản phẩm: ").strip().lower()

        # input: nhập danh sách từ khóa
        keywords = input("Nhập danh sách từ khóa (cách nhau bởi dấu phẩy): ")

        keyword_list = [keyword.strip() for keyword in keywords.split(",") if keyword.strip() != ""]

        # output: hiển thị báo cáo thống kê
        print("\n===== BÁO CÁO THỐNG KÊ SẢN PHẨM =====")
        print("Tên shop:", shop_name)
        print("Tên sản phẩm:", product_name)
        print("Mô tả sản phẩm:", product_description)
        print("Độ dài mô tả sản phẩm:", len(product_description))
        print("Danh mục sản phẩm:", category)
        print("Danh sách từ khóa:", keyword_list)
        print("Số lượng từ khóa:", len(keyword_list))
        print("Mô tả viết thường:", product_description.lower())
        print("Mô tả viết hoa:", product_description.upper())

    elif choice == 2:

        if shop_name == "":
            print("Chưa có tên shop")
            continue

        # output: hiển thị tên shop ban đầu
        print("Tên shop ban đầu:", shop_name)

        normalized_shop = shop_name.strip().lower()
        normalized_shop = normalized_shop.replace(" ", "-")

        if not normalized_shop.startswith("shop-"):
            normalized_shop = "shop-" + normalized_shop

        # output: hiển thị tên shop sau chuẩn hóa
        print("Tên shop sau khi chuẩn hóa:", normalized_shop)

    elif choice == 3:

        # input: nhập mã giảm giá
        discount_code = input("Nhập mã giảm giá: ").strip()

        if discount_code == "":
            print("Mã giảm giá không được rỗng")

        elif " " in discount_code:
            print("Mã giảm giá không được chứa khoảng trắng")

        elif len(discount_code) < 6 or len(discount_code) > 12:
            print("Mã giảm giá phải có độ dài từ 6 đến 12 ký tự")

        elif discount_code != discount_code.upper():
            print("Mã giảm giá phải được viết hoa toàn bộ")

        elif not discount_code.isalnum():
            print("Mã giảm giá chỉ được chứa chữ cái và chữ số")

        elif not discount_code.startswith("SALE"):
            print("Mã giảm giá phải bắt đầu bằng chuỗi SALE")

        else:
            print("Mã giảm giá hợp lệ")

            discount_code_list.append(discount_code)

            # output: hiển thị danh sách mã giảm giá
            print("Danh sách mã giảm giá hiện tại:", discount_code_list)

    elif choice == 4:

        if product_description == "":
            print("Chưa có mô tả sản phẩm")
            continue

        # input: nhập từ khóa cần tìm
        find_keyword = input("Nhập từ khóa cần tìm: ").strip()

        # input: nhập từ khóa thay thế
        replace_keyword = input("Nhập từ khóa thay thế: ").strip()

        if find_keyword in product_description:

            count_keyword = product_description.count(find_keyword)

            new_description = product_description.replace(find_keyword, replace_keyword)

            # output: hiển thị số lần xuất hiện
            print("Số lần xuất hiện của từ khóa:", count_keyword)

            # output: hiển thị mô tả sau thay thế
            print("Mô tả sau khi thay thế:")
            print(new_description)

        else:
            print("Không tìm thấy từ khóa trong mô tả sản phẩm")

    elif choice == 5:

        # output: thoát chương trình
        print("Thoát chương trình")
        break