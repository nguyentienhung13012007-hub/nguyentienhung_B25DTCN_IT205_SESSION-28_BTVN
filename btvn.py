from abc import ABC


class Employee(ABC):
    def __init__(self, emp_id, name, salary_day, work_days, allowance):
        self.id = emp_id
        self.name = name
        self.salary_day = salary_day
        self.work_days = work_days
        self.allowance = allowance

        self.total_income = 0
        self.income_type = ""

        self.calculate_income()
        self.classify_income()

    def calculate_income(self):
        self.total_income = (
            self.salary_day * self.work_days + self.allowance
        )

    def classify_income(self):
        if self.total_income < 9000000:
            self.income_type = "Thấp"

        elif self.total_income < 15000000:
            self.income_type = "Trung bình"

        elif self.total_income < 30000000:
            self.income_type = "Khá"

        else:
            self.income_type = "Cao"


class EmployeeManager:
    def __init__(self):
        self.employees = []

    def find_by_id(self, emp_id):
        for emp in self.employees:
            if emp.id.upper() == emp_id.upper():
                return emp
        return None

    def add_employee(self):
        try:
            emp_id = input("Nhập mã nhân viên: ").strip()

            if not emp_id:
                print("Mã nhân viên không được để trống!")
                return

            if self.find_by_id(emp_id):
                print("Mã nhân viên đã tồn tại!")
                return

            name = input("Nhập họ tên: ").strip()

            if not name:
                print("Tên không được để trống!")
                return

            salary_day = float(input("Nhập lương ngày: "))
            if salary_day < 0:
                print("Lương ngày phải >= 0")
                return

            work_days = int(input("Nhập số ngày công: "))
            if work_days < 0 or work_days > 31:
                print("Ngày công phải từ 0 -> 31")
                return

            allowance = float(input("Nhập phụ cấp: "))
            if allowance < 0:
                print("Phụ cấp phải >= 0")
                return

            employee = Employee(
                emp_id,
                name,
                salary_day,
                work_days,
                allowance
            )

            self.employees.append(employee)

            print("Thêm nhân viên thành công!")

        except ValueError:
            print("Dữ liệu nhập không hợp lệ!")

    def show_all(self):
        if not self.employees:
            print("Danh sách nhân viên trống!")
            return

        print("-" * 120)

        print(
            f"{'ID':<10}"
            f"{'Tên':<25}"
            f"{'Lương ngày':<15}"
            f"{'Ngày công':<12}"
            f"{'Phụ cấp':<15}"
            f"{'Tổng TN':<15}"
            f"{'Loại':<15}"
        )

        print("-" * 120)

        for emp in self.employees:
            print(
                f"{emp.id:<10}"
                f"{emp.name:<25}"
                f"{emp.salary_day:<15,.0f}"
                f"{emp.work_days:<12}"
                f"{emp.allowance:<15,.0f}"
                f"{emp.total_income:<15,.0f}"
                f"{emp.income_type:<15}"
            )

    def update_employee(self):
        emp_id = input("Nhập mã nhân viên cần cập nhật: ")

        emp = self.find_by_id(emp_id)

        if emp is None:
            print("Không tìm thấy nhân viên!")
            return

        try:
            salary_day = float(input("Lương ngày mới: "))
            work_days = int(input("Ngày công mới: "))
            allowance = float(input("Phụ cấp mới: "))

            if salary_day < 0:
                print("Lương ngày phải >= 0")
                return

            if work_days < 0 or work_days > 31:
                print("Ngày công phải từ 0 -> 31")
                return

            if allowance < 0:
                print("Phụ cấp phải >= 0")
                return

            emp.salary_day = salary_day
            emp.work_days = work_days
            emp.allowance = allowance

            emp.calculate_income()
            emp.classify_income()

            print("Cập nhật thành công!")

        except ValueError:
            print("Dữ liệu không hợp lệ!")

    def delete_employee(self):
        emp_id = input("Nhập mã nhân viên cần xóa: ")

        emp = self.find_by_id(emp_id)

        if emp is None:
            print("Không tìm thấy nhân viên!")
            return

        choice = input(
            "Bạn có chắc muốn xóa nhân viên này không? (Y/N): "
        ).upper()

        if choice == "Y":
            self.employees.remove(emp)
            print("Đã xóa thành công!")
        else:
            print("Đã hủy xóa!")

    def search_employee(self):
        keyword = input(
            "Nhập tên cần tìm: "
        ).strip().lower()

        found = False

        for emp in self.employees:
            if keyword in emp.name.lower():
                print(
                    f"{emp.id} - "
                    f"{emp.name} - "
                    f"{emp.total_income:,.0f} - "
                    f"{emp.income_type}"
                )
                found = True

        if not found:
            print("Không tìm thấy nhân viên phù hợp!")

    def statistics(self):
        low = 0
        medium = 0
        good = 0
        high = 0

        for emp in self.employees:
            if emp.income_type == "Thấp":
                low += 1

            elif emp.income_type == "Trung bình":
                medium += 1

            elif emp.income_type == "Khá":
                good += 1

            else:
                high += 1

        print("\n===== THỐNG KÊ =====")
        print(f"Thấp       : {low}")
        print(f"Trung bình : {medium}")
        print(f"Khá        : {good}")
        print(f"Cao        : {high}")


def main():
    manager = EmployeeManager()

    while True:
        print("\n========== MENU ==========")
        print("1. Hiển thị danh sách nhân viên")
        print("2. Thêm nhân viên mới")
        print("3. Cập nhật nhân viên")
        print("4. Xóa nhân viên")
        print("5. Tìm kiếm nhân viên")
        print("6. Thống kê")
        print("7. Thoát")
        print("==========================")

        choice = input("Nhập lựa chọn: ")

        match choice:
            case "1":
                manager.show_all()

            case "2":
                manager.add_employee()

            case "3":
                manager.update_employee()

            case "4":
                manager.delete_employee()

            case "5":
                manager.search_employee()

            case "6":
                manager.statistics()

            case "7":
                print(
                    "Cảm ơn bạn đã sử dụng hệ thống quản lý nhân sự!"
                )
                break

            case _:
                print("Lựa chọn không hợp lệ!")


main()