# Hậu quả của việc để thuộc tính points tự do (public):
#
# Nếu để public, hệ thống sẽ gặp rủi ro cao về Tính toàn vẹn dữ liệu (Data Integrity). Khi dữ liệu rác (số âm hoặc chuỗi chữ) lọt vào cơ sở dữ liệu, các phép toán tính toán sau này (như cộng thêm điểm add_points) chắc chắn sẽ văng lỗi TypeError gây sập ứng dụng (crash). Nguy hiểm hơn, nó có thể dẫn đến việc khách hàng bị trừ sạch điểm hoặc tích lũy điểm ảo ngoài tầm kiểm soát.
#
# Decorator dùng để tạo "bộ lọc" kiểm tra dữ liệu trước khi gán:
#
# Ta cần sử dụng Decorator @points.setter kết hợp với một @property (Getter) trùng tên. @points.setter đóng vai trò như một màng lọc (Validator) giúp ta lồng các điều kiện if-else vào bên trong để kiểm tra dữ liệu trước khi chính thức lưu vào biến private __points.
#
# Tại sao truyền tham số self vào hàm is_eligible_for_voucher là thiết kế tồi?
#
# Tham số self đại diện cho một đối tượng (instance) cụ thể đang thực thi. Trong khi đó, logic hàm này chỉ kiểm tra một số tiền (bill_amount >= 200000) mà hoàn toàn không dùng đến bất cứ thông tin nào của chiếc thẻ (như tên khách, số điểm). Việc ép phải có self khiến hàm bị phụ thuộc vào một đối tượng "ảo" một cách vô lý, gây lãng phí bộ nhớ và khó khăn trong việc tái sử dụng code.
#
# Decorator phù hợp và sự khác biệt giữa @staticmethod và @classmethod:
#
# Ta cần sử dụng Decorator @staticmethod (Phương thức tĩnh).
#
# Sự khác biệt:
#
# @staticmethod: Hoàn toàn không nhận tham số ẩn nào cả (self hay cls). Nó hoạt động như một hàm tự do thông thường, chỉ được gom nhóm vào trong Class vì lý do ngữ nghĩa logic.
#
# @classmethod: Bắt buộc phải nhận tham số cls (đại diện cho chính Class đó) làm tham số đầu tiên, dùng khi hàm cần truy cập hoặc sửa đổi các thuộc tính chung của Class (Class Attribute).

class MemberCard:
    def __init__(self, customer_name: str, points: int = 0):
        self.customer_name = customer_name
        self.__points = 0
        self.points = points

    @property
    def points(self) -> int:
        return self.__points

    @points.setter
    def points(self, value):
        if isinstance(value, int) and value >= 0:
            self.__points = value
        else:
            print(" Dữ liệu điểm không hợp lệ! (Phải là số nguyên và không được âm)")

    def add_points(self, amount: int):
        if isinstance(amount, int) and amount > 0:
            self.points += amount
        else:
            print(" Số điểm cộng thêm phải là số nguyên lớn hơn 0!")

    @staticmethod
    def is_eligible_for_voucher(bill_amount: float) -> bool:
        return bill_amount >= 200000


if __name__ == "__main__":
    print("====== HỆ THỐNG THẺ THÀNH VIÊN RIKKEI COFFEE ======")

    card1 = MemberCard("Le Van C", 100)
    print(f"Khách hàng: {card1.customer_name} | Điểm ban đầu: {card1.points}")

    print("\n[TEST 1] Thu ngân gán nhầm điểm thành -50:")
    card1.points = -50

    print("[TEST 2] Thu ngân gán nhầm điểm thành chuỗi 'một trăm':")
    card1.points = "một trăm"

    print(f"-> Điểm hiện tại của {card1.customer_name} sau các lần gán sai: {card1.points} (Vẫn an toàn!)")

    print("\n[TEST 3] Kiểm tra Voucher trực tiếp từ Class cho khách vãng lai:")

    bill = 250000
    result = MemberCard.is_eligible_for_voucher(bill)

    print(f"Hóa đơn {bill:,} VNĐ có được tặng Voucher không? -> {result}")
    print("====================================================")