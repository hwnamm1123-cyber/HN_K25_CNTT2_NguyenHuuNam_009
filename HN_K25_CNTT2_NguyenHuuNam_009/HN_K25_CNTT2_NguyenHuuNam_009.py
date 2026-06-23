class HouseholdBill:
    def __init__(self, bill_id, owner_name, address, electric_usage, electric_price, water_usage, water_price, service_fee):
        self.id = bill_id
        self.owner_name = owner_name
        self.address = address
        self.electric_usage = electric_usage
        self.electric_price = electric_price
        self.water_usage = water_usage
        self.water_price = water_price
        self.service_fee = service_fee

        self.total_bill = 0.0
        self.bill_type = ""

        self.update_bill_status()

    def calculate_total_bill(self):
        self.total_bill = (self.electric_usage * self.electric_price) + (self.water_usage * self.water_price) + self.service_fee

    def classify_bill(self):
        if self.total_bill < 500000:
            self.bill_type = "Thấp"
        elif self.total_bill < 1500000:
            self.bill_type = "Trung binh"
        elif self.total_bill < 3000000:
            self.bill_type = "Cao"
        else:
            self.bill_type = "Rất cao"

    def update_bill_status(self):
        self.calculate_total_bill()
        self.classify_bill()


class HouseholdBillManager:
    def __init__(self):
        self.bills = []

    def is_id_exists(self, bill_id):
        return any(b.id.lower() == bill_id.lower() for b in self.bills)

    def add_bill(self):
        print("THÊM HÓA ĐƠN ĐIỆN NƯỚC MỚI")
        while True:
            bill_id = get_non_empty_string("Nhập mã hộ gia đình: ")
            if self.is_id_exists(bill_id):
                print(f"Mã hộ gia đình '{bill_id}' đã tồn tại!")
            else:
                break

        owner_name = get_non_empty_string("Nhập tên chủ hộ: ")
        address = get_non_empty_string("Nhập địa chỉ: ")
        electric_usage = get_valid_float("Nhập số điện đã sử dụng: ", min_value=0)
        electric_price = get_valid_float("Nhập đơn giá điện: ", min_value=0)
        water_usage = get_valid_float("Nhập số nước đẫ sử dụng: ", min_value=0)
        water_price = get_valid_float("Nhập đơn giá nước: ", min_value=0)
        service_fee = get_valid_float("Nhập phí dịch vụ: ", min_value=0)

        new_bill = HouseholdBill(bill_id, owner_name, address, electric_usage, electric_price, water_usage, water_price, service_fee)
        self.bills.append(new_bill)
        print("Thêm hóa đơn điện thành công!")

    def show_all(self):
        if not self.bills:
            print("Danh sach hoa don dien nuoc dang rong!")
            return

        print(f"{'Ma Ho'} | {'Ten chu ho'} | {'Dia chi'} | {'So dien'} | {'DG dien'} | {'So nuoc'} | {'DG nuoc'} | {'Phi DV'} | {'Tong tien'} | {'Phan loai'}")
        print("-" * 135)
        for b in self.bills:
            print(f"{b.id} | {b.owner_name} | {b.address} | {b.electric_usage} | {b.electric_price} | {b.water_usage} | {b.water_price} | {b.service_fee} | {b.total_bill} | {b.bill_type}")

    def update_bill(self):
        print("CẬP NHẬT HÓA ĐƠN ĐIỆN NƯỚC")
        bill_id = get_non_empty_string("Nhập mã hộ gia đình cần cập nhật: ")
        for b in self.bills:
            if b.id.lower() == bill_id.lower():
                print(f"\nCập nhật thông tin cho chủ hộ: {b.owner_name} ({b.id})")
                b.electric_usage = get_valid_float("Nhập số điện đã sử dụng mới: ", min_value=0)
                b.electric_price = get_valid_float("Nhập đơn giá điện mới: ", min_value=0)
                b.water_usage = get_valid_float("Nhập số nước đã sử dụng mới: ", min_value=0)
                b.water_price = get_valid_float("Nhập đơn giá nước mới: ", min_value=0)
                b.service_fee = get_valid_float("Nhập phí dịch vụ mới: ", min_value=0)
                b.update_bill_status()
                print("Cập nhật hóa đơn điện nước thành công!")
                return
        print("Không tìm thấy hóa đơn điện nước cần cập nhật!")

    def delete_bill(self):
        print("XÓA HÓA ĐƠN ĐIỆN NƯỚC")
        bill_id = get_non_empty_string("Nhập mã hộ gia đình cần xóa: ")
        for b in self.bills:
            if b.id.lower() == bill_id.lower():
                confirm = input(f"Bạn có chắc muốn xóa hóa đơn điện nước này không? (Y/N): ").strip().lower()
                match confirm:
                    case 'y':
                        self.bills.remove(b)
                        print("Xóa hóa đơn điện nước thành công!")
                    case 'n':
                        print("Đã hủy thao tác xóa")
                    case _:
                        print("Lựa chọn không hợp lệ!")
                return
        print("Khong tim thay hoa don dien nuoc can xoa!")

    def search_bill(self):
        print("TÌM KIẾM HÓA ĐƠN")
        keyword = get_non_empty_string("Nhập tên chủ hộ hoặc địa chỉ để tìm kiếm: ").lower()
        results = [b for b in self.bills if keyword in b.owner_name.lower() or keyword in b.address.lower()]

        if not results:
            print("Không tìm thấy chủ hộ phù hợp!")
            return

        print(f"KẾT QUẢ TÌM KIẾM CHO TỪ KHÓA '{keyword}'")
        print(f"{'Ma Ho':<10} | {'Ten chu ho':<20} | {'Dia chi':<20} | {'Tong tien':<12} | {'Phan loai'}")
        print("-" * 80)
        for b in results:
            print(f"{b.id:<10} | {b.owner_name:<20} | {b.address:<20} | {b.total_bill:<12,.0f} | {b.bill_type}")


def get_non_empty_string(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("Trường này không được để trống")


def get_valid_float(prompt, min_value):
    while True:
        try:
            value = float(input(prompt).replace(',', ''))
            if min_value is not None and value < min_value:
                print(f"Gia trị phải lớn hơn hoặc bằng {min_value}!")
                continue
            return value
        except ValueError:
            print("Định dạng k hợp lệ!")


def display_menu():
    print("================ MENU ================")
    print("1. Hiển thị danh sách hóa đơn điện nước")
    print("2. Thêm hóa đơn điện nước mới")
    print("3. Cập nhật hóa đơn điện nước")
    print("4. Xóa hóa đơn điện nước")
    print("5. Tìm kiếm hóa đơn")
    print("6. Thoát")
    return input("Nhập lựa chọn của bạn: ").strip()


def main():
    manager = HouseholdBillManager()

    while True:
        choice = display_menu()
        match choice:
            case '1':
                manager.show_all()
            case '2':
                manager.add_bill()
            case '3':
                manager.update_bill()
            case '4':
                manager.delete_bill()
            case '5':
                manager.search_bill()
            case '6':
                print("Cảm ơn bạn đã sử dụng hệ thống quản lý điện nước hộ gia đình!")
                break
            case _:
                print("Lựa chọn không hợp lệ!")


if __name__ == "__main__":
    main()