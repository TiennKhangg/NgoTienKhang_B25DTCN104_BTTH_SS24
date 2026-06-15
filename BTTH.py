class Drink:
    def __init__(self,id,name, price ):
        self.code = id
        self.name = name 
        self.__price = price
        self.__is_available = True
    @property
    def price(self):
        return self.__price
    @property
    def is_available(self):
        return self.__is_available
    def toggle_available(self):
        self.__is_available = not self.__is_available
menu = [
    Drink("CF01", "Cà phê sữa", 35000),
    Drink("TS01", "Trà sữa matcha", 45000),
    Drink("TD01", "Trà đào cam sả", 40000)
]

def case_1():
    
    if not menu:
        print("Danh sách trống")
    else:
        print("Menu sản phẩm: ")
        for i,drink in enumerate(menu):
            status = "Đang bán" if drink.is_available else "Ngừng bán"
            print(f"{i}. Mã đồ uống: {drink.code} | Tên đồ uống: {drink.name} | Giá: {drink.price} | Trạng thái: {status}")


def case_2():
    found = False
    print("Thêm đồ mới")
    new_id = input("Nhập mã món: ").strip().upper()
    for i, drink in enumerate(menu):
        if new_id == drink.code:
            found = True
    if found:
        print("Mã món đã tồn tại")
        return
    new_name = input("Nhập tên món: ").strip().title()
    for i, drink in enumerate(menu):
        if new_name == drink.name:
            found = True
    if found:
        print("Tên món đã tồn tại")
        return
    new_price = input("Nhập giá món: ")
    if not new_price.isdigit():
        print("Giá phải là số")
        return
    if int(new_price) < 0:
        print("Giá phải lớn hơn 0")
        return
    new_drink = Drink(new_id, new_name, new_price)
    menu.append(new_drink)
    print("Thêm món thành công")

def case_3():
    search = input("Nhập mã món: ").strip().upper()
    for drink in menu:
        if search == drink.code:
            drink.toggle_available()
            status = "Đang bán" if drink.is_available else "Ngừng bán"
            print(f"Đã cập nhật trạng thái: {status}")
            return
    print("Không tìm thấy")

while True:
    print("""HỆ THỐNG QUẢN LÝ THỰC ĐƠN RIKKEI COFFEE

1. Xem danh sách đồ uống
2. Thêm đồ uống mới
3. Cập nhật trạng thái kinh doanh
4. Thoát chương trình""")
    choice = int(input("Chọn chức năng: "))
    match choice:
        case 1:
            case_1()
        case 2:
            case_2()
        case 3:
            case_3()
        case 4:
            print("Thoát")
            break