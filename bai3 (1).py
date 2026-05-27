delivery_note = ""

while True:

    print("""
=+= HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =+=

1. Nhập dữ liệu đơn hàng và xem báo cáo thống kê
2. Chuẩn hóa mã đơn hàng
3. Ẩn số điện thoại khách hàng
4. Tìm kiếm và thay thế từ khóa trong ghi chú giao hàng
5. Thoát chương trình
""")

    menu_choice = input(
        "Mời bạn chọn chức năng (1-5): "
    )

    if not menu_choice.isdigit():

        print("""
[LỖI] Lựa chọn không hợp lệ
""")

        continue

    menu_choice = int(menu_choice)

    match menu_choice:

        case 1:

            sender_name = input(
                "Nhập tên người gửi: "
            )

            sender_phone = input(
                "Nhập số điện thoại người gửi: "
            )

            pickup_address = input(
                "Nhập địa chỉ lấy hàng: "
            )

            receiver_name = input(
                "Nhập tên người nhận: "
            )

            receiver_phone = input(
                "Nhập số điện thoại người nhận: "
            )

            delivery_address = input(
                "Nhập địa chỉ giao hàng: "
            )

            delivery_note_input = input(
                "Nhập ghi chú giao hàng: "
            )

            if not sender_name.strip():

                print("""
Tên người gửi không được bỏ trống
""")

                continue

            if not sender_phone.strip():

                print("""
Số điện thoại người gửi không được bỏ trống
""")

                continue

            if not pickup_address.strip():

                print("""
Địa chỉ lấy hàng không được bỏ trống
""")

                continue

            if not receiver_name.strip():

                print("""
Tên người nhận không được bỏ trống
""")

                continue

            if not receiver_phone.strip():

                print("""
Số điện thoại người nhận không được bỏ trống
""")

                continue

            if not delivery_address.strip():

                print("""
Địa chỉ giao hàng không được bỏ trống
""")

                continue

            if not delivery_note_input.strip():

                print("""
Ghi chú giao hàng không được bỏ trống
""")

                continue

            normalized_sender_name = (
                sender_name.strip().title()
            )

            normalized_receiver_name = (
                receiver_name.strip().title()
            )

            normalized_pickup_address = (
                pickup_address.strip()
            )

            normalized_delivery_address = (
                delivery_address.strip()
            )

            normalized_note = (
                delivery_note_input.strip()
            )

            delivery_note = (
                normalized_note
            )

            note_length = len(
                normalized_note
            )

            word_count = len(
                normalized_note.split()
            )

            lowercase_note = (
                normalized_note.lower()
            )

            uppercase_note = (
                normalized_note.upper()
            )

            print("""
===== BÁO CÁO THỐNG KÊ =====
""")

            print(
                "Tên người gửi:",
                normalized_sender_name
            )

            print(
                "Tên người nhận:",
                normalized_receiver_name
            )

            print(
                "Địa chỉ lấy hàng:",
                normalized_pickup_address
            )

            print(
                "Địa chỉ giao hàng:",
                normalized_delivery_address
            )

            print(
                "Ghi chú giao hàng:",
                normalized_note
            )

            print(
                "Độ dài ghi chú:",
                note_length
            )

            print(
                "Số lượng từ:",
                word_count
            )

            print(
                "Ghi chú chữ thường:",
                lowercase_note
            )

            print(
                "Ghi chú chữ hoa:",
                uppercase_note
            )

        case 2:

            order_code = input(
                "Nhập mã đơn hàng: "
            )

            if not order_code.strip():

                print("""
Mã đơn hàng không được bỏ trống
""")

                continue

            normalized_order_code = (
                order_code
                .strip()
                .upper()
                .replace(" ", "-")
            )

            if not normalized_order_code.startswith(
                "GRAB-"
            ):

                normalized_order_code = (
                    "GRAB-"
                    + normalized_order_code
                )

            print(
                "Mã đơn hàng ban đầu:",
                order_code
            )

            print(
                "Mã đơn hàng chuẩn hóa:",
                normalized_order_code
            )

        case 3:

            sender_phone = input(
                "Nhập số điện thoại người gửi: "
            )

            receiver_phone = input(
                "Nhập số điện thoại người nhận: "
            )

            if (
                not sender_phone.isdigit()
                or not receiver_phone.isdigit()
            ):

                print("""
Số điện thoại không hợp lệ
""")

            elif (
                len(sender_phone) != 10
                or len(receiver_phone) != 10
            ):

                print("""
Số điện thoại không hợp lệ:
Số điện thoại phải có đúng 10 ký tự
""")

            else:

                hidden_sender_phone = (
                    sender_phone[:3]
                    + "*****"
                    + sender_phone[-2:]
                )

                hidden_receiver_phone = (
                    receiver_phone[:3]
                    + "*****"
                    + receiver_phone[-2:]
                )

                print(
                    "SĐT người gửi:",
                    hidden_sender_phone
                )

                print(
                    "SĐT người nhận:",
                    hidden_receiver_phone
                )

        case 4:

            if not delivery_note:

                print("""
Chưa có ghi chú giao hàng để tìm kiếm
""")

                continue

            old_keyword = input(
                "Nhập từ khóa cần tìm: "
            )

            new_keyword = input(
                "Nhập từ khóa thay thế: "
            )

            if old_keyword in delivery_note:

                keyword_count = (
                    delivery_note.count(
                        old_keyword
                    )
                )

                updated_note = (
                    delivery_note.replace(
                        old_keyword,
                        new_keyword
                    )
                )

                print(
                    "Số lần xuất hiện:",
                    keyword_count
                )

                print("""
Ghi chú sau khi thay thế:
""")

                print(
                    updated_note
                )

            else:

                print("""
Không tìm thấy từ khóa
""")

        case 5:

            print("""
Thoát chương trình
""")

            break

        case _:

            print("""
[LỖI] Vui lòng chọn từ 1 đến 5
""")