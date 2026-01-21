# ===============================
# Product Management System
# ===============================

# ---------- Base Class ----------
class Product:
    def __init__(self, product_id, name, price):
        if not product_id:
            raise ValueError("Product ID cannot be empty")
        if not name:
            raise ValueError("Product name cannot be empty")
        if price <= 0:
            raise ValueError("Price must be positive")
        self.product_id = product_id
        self.name = name
        self.price = price

    def show_info(self):
        print(f"รหัส: {self.product_id} | ชื่อ: {self.name} | ราคา: {self.price} บาท")


# ---------- Food Product ----------
class FoodProduct(Product):
    def __init__(self, product_id, name, price, expire_date):
        super().__init__(product_id, name, price)
        if not expire_date:
            raise ValueError("Expire date cannot be empty")
        self.expire_date = expire_date

    def show_info(self):
        super().show_info()
        print(f"วันหมดอายุ: {self.expire_date}")


# ---------- Electronic Product ----------
class ElectronicProduct(Product):
    def __init__(self, product_id, name, price, warranty_year):
        super().__init__(product_id, name, price)
        if warranty_year < 0:
            raise ValueError("Warranty year must be non-negative")
        self.warranty_year = warranty_year

    def show_info(self):
        super().show_info()
        print(f"รับประกัน: {self.warranty_year} ปี")


# ---------- Main Program ----------
products = []

while True:
    print("\n Advanced Product Management System ")
    print("1. เพิ่มสินค้าอาหาร")
    print("2. เพิ่มสินค้าอิเล็กทรอนิกส์")
    print("3. แสดงสินค้าทั้งหมด")
    print("4. ลบสินค้า")
    print("5. ออกจากโปรแกรม")

    choice = input("เลือกเมนู: ")

    # เพิ่มสินค้าอาหาร
    if choice == "1":
        pid = input("รหัสสินค้า: ")
        name = input("ชื่อสินค้า: ")
        price = float(input("ราคา: "))
        exp = input("วันหมดอายุ: ")
        products.append(FoodProduct(pid, name, price, exp))
        print("เพิ่มสินค้าอาหารเรียบร้อย")

    # เพิ่มสินค้าอิเล็กทรอนิกส์
    elif choice == "2":
        pid = input("รหัสสินค้า: ")
        name = input("ชื่อสินค้า: ")
        price = float(input("ราคา: "))
        war = int(input("ระยะเวลารับประกัน (ปี): "))
        products.append(ElectronicProduct(pid, name, price, war))
        print("เพิ่มสินค้าอิเล็กทรอนิกส์เรียบร้อย")

    # แสดงสินค้าทั้งหมด
    elif choice == "3":
        if not products:
            print("ไม่มีสินค้าในระบบ")
        else:
            for p in products:
                p.show_info()
                print("--------------------")

    # ลบสินค้า
    elif choice == "4":
        pid = input("กรอกรหัสสินค้าที่ต้องการลบ: ")
        found = False
        for p in products:
            if p.product_id == pid:
                products.remove(p)
                print("ลบสินค้าเรียบร้อย")
                found = True
                break
        if not found:
            print("ไม่พบสินค้าที่ต้องการลบ")

    # ออกจากโปรแกรม
    elif choice == "5":
        print("ออกจากโปรแกรม")
        break

    # เมนูไม่ถูกต้อง
    else:
        print("เมนูไม่ถูกต้อง")