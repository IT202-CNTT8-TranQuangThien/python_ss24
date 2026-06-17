import re


class MemberCard:
    point_value_vnd = 1000

    def __init__(self, card_id: str, name: str):
        self.card_id = card_id.strip().upper()
        self.name = name.strip().title()
        self.__points = 0
        self.__tier = "Standard"

    @property
    def points(self) -> int:
        return self.__points

    @property
    def tier(self) -> str:
        return self.__tier

    @staticmethod
    def is_valid_card_id(card_id: str) -> bool:
        return bool(re.match(r"^RC\d{2}$", card_id.strip().upper()))

    @classmethod
    def update_point_value(cls, new_value: int):
        cls.point_value_vnd = new_value

    def earn_points(self, bill_amount: int):
        points_earned = bill_amount // 10000
        self.__points += points_earned
        print(f"\nKhách hàng: {self.name}")
        print(f"Hóa đơn: {bill_amount:,} VNĐ")
        print(f"Số điểm được tích: {points_earned}")

        if self.__points >= 100 and self.__tier != "VIP":
            self.__tier = "VIP"
            print("\nChúc mừng! Khách hàng đã được nâng hạng lên VIP.")

        print(f"Tổng điểm hiện tại: {self.__points}")
        print(f"Hạng thẻ hiện tại: {self.__tier}")

    def redeem_points(self, points_to_use: int):
        if points_to_use <= 0:
            print("\nSố điểm sử dụng phải lớn hơn 0!")
            return
        if points_to_use > self.__points:
            print("\nKhông thể đổi điểm!")
            print("Số điểm muốn sử dụng vượt quá số điểm hiện có.")
            print(f"Điểm hiện tại của khách: {self.__points}")
            print("Điểm cũ được giữ nguyên:")
            print(f"Số điểm sau giao dịch: {self.__points}")
            return

        self.__points -= points_to_use
        discount = points_to_use * MemberCard.point_value_vnd
        print(f"\nĐã trừ {points_to_use} điểm.")
        print(f"Khách hàng được giảm giá {discount:,} VNĐ vào hóa đơn!")
        print(f"Số điểm còn lại: {self.__points}")
        print(f"Hạng thẻ hiện tại: {self.__tier}")


if __name__ == "__main__":
    cards_list = [
        MemberCard("RC01", "Nguyen Van A"),
        MemberCard("RC02", "Tran Thi B")
    ]
    cards_list[0].earn_points(1500000)
    cards_list[1].earn_points(200000)

    while True:
        print("\n===== HỆ THỐNG THẺ THÀNH VIÊN RIKKEI COFFEE =====")
        print("1. Xem danh sách thẻ thành viên")
        print("2. Đăng ký thẻ mới")
        print("3. Khách mua hàng (Tích điểm)")
        print("4. Khách dùng điểm (Đổi ưu đãi)")
        print("5. Cập nhật tỷ giá quy đổi điểm (Hệ thống)")
        print("6. Thoát chương trình")
        print("======================================================")

        choice = input("Chọn chức năng (1-6): ").strip()

        if choice == "1":
            print("\n----- DANH SÁCH THẺ THÀNH VIÊN -----")
            if not cards_list:
                print("Hệ thống chưa có thẻ nào.")
            else:
                for idx, card in enumerate(cards_list, start=1):
                    print(
                        f"{idx}. Mã: {card.card_id} | Tên: {card.name:<15} | Điểm: {card.points:<3} | Hạng: {card.tier}")

        elif choice == "2":
            print("\n--- ĐĂNG KÝ THẺ THÀNH VIÊN MỚI ---")
            card_id = input("Nhập mã thẻ: ").strip().upper()

            if not MemberCard.is_valid_card_id(card_id):
                print("\nMã thẻ không hợp lệ! (Phải bắt đầu bằng 'RC' và kèm theo đúng 2 chữ số).")
                continue

            duplicate = False
            for card in cards_list:
                if card.card_id == card_id:
                    duplicate = True
                    break

            if duplicate:
                print("\nMã thẻ đã tồn tại trong hệ thống!")
                print("Vui lòng kiểm tra lại.")
                continue

            name = input("Nhập tên khách hàng: ")
            new_card = MemberCard(card_id, name)
            cards_list.append(new_card)

            print("\nĐăng ký thẻ thành viên thành công!")
            print(f"Mã thẻ: {new_card.card_id}")
            print(f"Tên khách hàng: {new_card.name}")
            print(f"Điểm ban đầu: {new_card.points}")
            print(f"Hạng thẻ: {new_card.tier}")

        elif choice == "3":
            print("\n--- KHÁCH MUA HÀNG - TÍCH ĐIỂM ---")
            card_id = input("Nhập mã thẻ: ").strip().upper()

            found_card = None
            for card in cards_list:
                if card.card_id == card_id:
                    found_card = card
                    break

            if not found_card:
                print("\nKhông tìm thấy mã thẻ này trong hệ thống!")
                continue

            try:
                bill_amount = int(input("Nhập tổng tiền hóa đơn: "))
                if bill_amount < 0:
                    print("\nSố tiền không được âm!")
                    continue
                found_card.earn_points(bill_amount)
            except ValueError:
                print("\nSố tiền hóa đơn phải là số nguyên!")

        elif choice == "4":
            print("\n--- KHÁCH DÙNG ĐIỂM - ĐỔI ƯU ĐÃI ---")
            card_id = input("Nhập mã thẻ: ").strip().upper()

            found_card = None
            for card in cards_list:
                if card.card_id == card_id:
                    found_card = card
                    break

            if not found_card:
                print("\nKhông tìm thấy mã thẻ này trong hệ thống!")
                continue

            try:
                points_to_use = int(input("Nhập số điểm muốn sử dụng: "))
                found_card.redeem_points(points_to_use)
            except ValueError:
                print("\nSố điểm sử dụng phải là số nguyên!")

        elif choice == "5":
            print("\n--- CẬP NHẬT TỶ GIÁ QUY ĐỔI ĐIỂM ---")
            print(f"Tỷ giá hiện tại: 1 điểm = {MemberCard.point_value_vnd:,} VNĐ")
            try:
                new_value = int(input("Nhập tỷ giá mới cho 1 điểm: "))
                if new_value <= 0:
                    print("\nTỷ giá phải lớn hơn 0!")
                    continue
                MemberCard.update_point_value(new_value)
                print("\nCập nhật tỷ giá thành công!")
                print(f"Tỷ giá mới: 1 điểm = {MemberCard.point_value_vnd:,} VNĐ")
            except ValueError:
                print("\nTỷ giá phải là số nguyên!")

        elif choice == "6":
            print("\nCảm ơn bạn đã sử dụng hệ thống thẻ thành viên Rikkei Coffee!")
            break

        else:
            print("\nLựa chọn không hợp lệ! Vui lòng chọn từ 1-6.")