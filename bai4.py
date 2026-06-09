patient_records = [
    "BN001-Nguyen Van A-1985-Viem Phoi",
    "BN002-Tran Thi B-1990-Sot Xuat Huyet",
    "BN003-Le Van C-2015-Viem Phe Quan"
]

def find_patient_index(records, patient_id):
    """Tìm index bệnh nhân theo mã BN."""
    pid = patient_id.strip().upper()
    for i, record in enumerate(records):
        if record.startswith(pid):
            return i
    return -1

def display_records(records):
    """Hiển thị danh sách hồ sơ bệnh án."""
    if not records:
        print("Hệ thống hiện chưa có hồ sơ nào.")
    else:
        print("DANH SÁCH BỆNH NHÂN")
        for i, record in enumerate(records, start=1):
            pid, name, year, diag = record.split("-")
            print(f"{i}. [{pid}] {name:<15} | Năm sinh: {year} | Chẩn đoán: {diag}")

def add_patient(records):
    """Thêm hồ sơ bệnh nhân mới."""
    print("--- THÊM HỒ SƠ BỆNH NHÂN MỚI ---")
    pid = input("Nhập mã bệnh nhân: ").upper()
    if not pid:
        print("Mã bệnh nhân không được để trống!")
        return
    if find_patient_index(records, pid) != -1:
        print("Mã bệnh nhân đã tồn tại!")
        return

    name = input("Nhập tên bệnh nhân: ").title().replace("-", " ")
    if not name:
        print("Tên bệnh nhân không được để trống!")
        return

    year = input("Nhập năm sinh: ")
    current_year = 2026
    if not year.isdigit() or not (1900 <= int(year) <= current_year):
        print("Năm sinh không hợp lệ, vui lòng nhập lại!")
        return

    diag = input("Nhập chẩn đoán: ").capitalize().replace("-", " ")
    if not diag:
        print("Chẩn đoán bệnh không được để trống!")
        return

    new_record = f"{pid}-{name}-{year}-{diag}"
    records.append(new_record)
    print("Thêm hồ sơ bệnh nhân thành công!")
    print("Dữ liệu lưu:", new_record)

def update_diagnosis(records):
    """Cập nhật chẩn đoán theo mã BN."""
    print("CẬP NHẬT CHẨN ĐOÁN THEO MÃ BN")
    pid = input("Nhập mã bệnh nhân cần cập nhật: ").upper()
    if not pid:
        print("Mã bệnh nhân không được để trống!")
        return
    idx = find_patient_index(records, pid)
    if idx == -1:
        print(f"Không tìm thấy bệnh nhân mang mã {pid}!")
        return
    pid, name, year, diag = records[idx].split("-")
    print(f"Tìm thấy bệnh nhân: {name}")
    print(f"Chẩn đoán hiện tại: {diag}")
    new_diag = input("Nhập chẩn đoán mới: ").capitalize().replace("-", " ")
    if not new_diag:
        print("Chẩn đoán bệnh không được để trống!")
        return
    records[idx] = f"{pid}-{name}-{year}-{new_diag}"
    print("Cập nhật chẩn đoán thành công!")

def generate_age_report(records):
    """Báo cáo phân loại bệnh nhân theo độ tuổi."""
    print("BÁO CÁO PHÂN LOẠI THEO ĐỘ TUỔI")
    current_year = 2026
    child = adult = senior = 0
    for record in records:
        _, _, year, _ = record.split("-")
        age = current_year - int(year)
        if age < 16:
            child += 1
        elif age <= 60:
            adult += 1
        else:
            senior += 1
    print(f"Trẻ em: {child} bệnh nhân")
    print(f"Trưởng thành: {adult} bệnh nhân")
    print(f"Người cao tuổi: {senior} bệnh nhân")

def main():
    while True:
        print("HỆ THỐNG QUẢN LÝ BỆNH ÁN RIKKEI HOSPITAL")
        print("1. Xem danh sách hồ sơ bệnh án")
        print("2. Thêm hồ sơ bệnh nhân mới")
        print("3. Cập nhật chẩn đoán theo Mã BN")
        print("4. Báo cáo phân loại theo độ tuổi")
        print("5. Thoát chương trình")
        choice = input("Chọn chức năng (1-5): ")

        match choice:
            case "1":
                display_records(patient_records)
            case "2":
                add_patient(patient_records)
            case "3":
                update_diagnosis(patient_records)
            case "4":
                generate_age_report(patient_records)
            case "5":
                print("Thoát!")
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1-5!")

main()