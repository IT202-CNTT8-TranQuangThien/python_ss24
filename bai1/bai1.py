# Vi phạm tính chất cốt lõi nào?
#
# Việc gán trực tiếp order_table1.total_amount = 0 từ bên ngoài vi phạm nghiêm trọng Tính đóng gói (Encapsulation) trong OOP. Tính đóng gói yêu cầu trạng thái bên trong của một đối tượng phải được che giấu và chỉ có thể thay đổi thông qua các phương thức công khai được định nghĩa hợp pháp.
#
# Cơ chế Name Mangling trong Python:
#
# Để kích hoạt cơ chế Name Mangling nhằm che giấu thuộc tính, ta cần thêm hai dấu gạch dưới liền nhau (__) vào trước tên biến. Cụ thể, đổi total_amount thành __total_amount. Lúc này Python sẽ tự động đổi tên thuộc tính này thành _CoffeeOrder__total_amount ở background, khiến các truy cập trực tiếp từ bên ngoài bằng tên cũ bị chặn đứng.
#
# Decorator dùng để xem dữ liệu (Chỉ đọc):
#
# Ta cần dùng Decorator @property (tạo ra một Getter). Nó cho phép lập trình viên truy cập vào một hàm để lấy giá trị như thể đang đọc một thuộc tính thông thường (ví dụ: order.total_amount), nhưng không thể dùng phép gán = để sửa đổi nó trừ khi ta định nghĩa thêm một hàm @total_amount.setter.
#
# Bản chất hành động self.vat_rate = new_rate trong mã nguồn cũ:
#
# Python thực chất đang tạo ra một thuộc tính instance mới (Instance Attribute) trùng tên nằm riêng trong đối tượng order_table1, thay vì sửa đổi thuộc tính chung của lớp (Class Attribute). Điều này vô tình che mờ (shadowing) biến class vat_rate đối với riêng bàn 1, khiến giá trị thuế của bàn 1 bị tách biệt, không đồng bộ với toàn bộ hệ thống (bàn 2 và các bàn khác).
#
# Decorator và tham số để đồng bộ biến Class:
#
# Ta phải cấu trúc lại phương thức bằng cách sử dụng Decorator @classmethod, đồng thời thay thế tham số đại diện đối tượng self bằng tham số đại diện cho lớp là cls. Khi đó bên trong hàm, ta dùng cls.vat_rate = new_rate để cập nhật trực tiếp lên phạm vi toàn hệ thống.

class CoffeeOrder:

    _vat_rate = 0.10

    def __init__(self, table_number: str):
        self.table_number = table_number

        self.__total_amount = 0

    @property
    def total_amount(self) -> float:
        return self.__total_amount

    @classmethod
    def update_vat_rate(cls, new_rate: float):
        if 0 <= new_rate <= 1:
            cls._vat_rate = new_rate
        else:
            print(" Mức thuế nhập vào không hợp lệ!")

    @property
    def vat_rate(self) -> float:
        return CoffeeOrder._vat_rate

    def add_item(self, price: float):
        if price > 0:
            self.__total_amount += price
        else:
            print(" Giá tiền món ăn phải lớn hơn 0!")

    def calculate_final_bill(self) -> float:
        return self.__total_amount + (self.__total_amount * CoffeeOrder._vat_rate)



if __name__ == "__main__":

    order_table1 = CoffeeOrder("Bàn 1")
    order_table2 = CoffeeOrder("Bàn 2")

    # Khách gọi món
    order_table1.add_item(50000)
    order_table2.add_item(30000)


    try:
        order_table1.total_amount = 0
    except AttributeError:
        pass

    CoffeeOrder.update_vat_rate(0.08)

    print(f"Tổng tiền Bàn 1 (sau VAT): {order_table1.calculate_final_bill()} VNĐ")
    print(f"Thuế VAT đang áp dụng cho Bàn 1: {order_table1.vat_rate}")
    print(f"Thuế VAT đang áp dụng cho Bàn 2: {order_table2.vat_rate}")