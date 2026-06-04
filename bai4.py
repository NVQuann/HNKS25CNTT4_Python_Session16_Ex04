# String dùng để tách, ghép và chuẩn hóa dữ liệu bệnh án
# List dùng để lưu danh sách hồ sơ bệnh nhân
# find_patient_index() trả về index hoặc -1
# Các hàm còn lại xử lý nghiệp vụ và không trả về giá trị
# records được truyền theo tham chiếu nên thay đổi trong hàm sẽ cập nhật dữ liệu gốc

CURRENT_YEAR = 2026

patient_records = [
    "BN001-Nguyen Van A-1985-Viem Phoi",
    "BN002-Tran Thi B-1990-Sot Xuat Huyet",
    "BN003-Le Van C-2015-Viem Phe Quan"
]

def find_patient_index(records, patient_id):
    patient_id = patient_id.strip().upper()

    for i in range(len(records)):
        if records[i].startswith(patient_id + "-"):
            return i
    return -1


def display_records(records):
    if len(records) == 0:
        print("Hệ thống hiện chưa có hồ sơ nào.")
        return

    print("--- DANH SÁCH BỆNH NHÂN ---")

    for i in range(len(records)):
        data = records[i].split("-")

        print(f"{i + 1}. [{data[0]}] {data[1]} | Năm sinh: {data[2]} | Chẩn đoán: {data[3]}")

    print("---------------------------------")


def add_patient(records):
    print("--- THÊM HỒ SƠ BỆNH NHÂN MỚI ---")

    patient_id = input("Nhập mã bệnh nhân: ").strip().upper()

    if find_patient_index(records, patient_id) != -1:
        print("Mã bệnh nhân đã tồn tại!")
        return

    name = input("Nhập tên bệnh nhân: ").strip()
    name = name.replace("-", " ").title()

    while True:
        birth_year = input("Nhập năm sinh: ").strip()

        if birth_year.isdigit():
            year = int(birth_year)

            if 1900 <= year <= CURRENT_YEAR:
                break

        print("Năm sinh không hợp lệ, vui lòng nhập lại!")

    diagnosis = input("Nhập chẩn đoán: ").strip()
    diagnosis = diagnosis.replace("-", " ").capitalize()

    record = "-".join([
        patient_id,
        name,
        birth_year,
        diagnosis
    ])

    records.append(record)

    print("Thêm hồ sơ bệnh nhân thành công!")
    print(record)


def update_diagnosis(records):
    print("--- CẬP NHẬT CHẨN ĐOÁN THEO MÃ BN ---")

    patient_id = input("Nhập mã bệnh nhân cần cập nhật: ").strip().upper()

    index = find_patient_index(records, patient_id)

    if index == -1:
        print(f"Không tìm thấy bệnh nhân mang mã {patient_id}!")
        return

    data = records[index].split("-")

    print(f"Tìm thấy bệnh nhân: {data[1]}")
    print(f"Chẩn đoán hiện tại: {data[3]}")

    new_diagnosis = input("Nhập chẩn đoán mới: ").strip()
    new_diagnosis = new_diagnosis.replace("-", " ").capitalize()

    data[3] = new_diagnosis

    records[index] = "-".join(data)

    print("Cập nhật chẩn đoán thành công!")
    print("Dữ liệu mới được lưu:")
    print(records[index])


def generate_age_report(records):
    print("--- BÁO CÁO PHÂN LOẠI THEO ĐỘ TUỔI ---")

    tre_em = 0
    truong_thanh = 0
    cao_tuoi = 0

    for record in records:
        data = record.split("-")
        age = CURRENT_YEAR - int(data[2])
        if age < 16:
            tre_em += 1
        elif age <= 60:
            truong_thanh += 1
        else:
            cao_tuoi += 1

    print(f"Trẻ em: {tre_em} bệnh nhân")
    print(f"Trưởng thành: {truong_thanh} bệnh nhân")
    print(f"Người cao tuổi: {cao_tuoi} bệnh nhân")
    print("--------------------------------------")


def main():
    while True:
        print("===== HỆ THỐNG QUẢN LÝ BỆNH ÁN RIKKEI HOSPITAL =====")
        print("1. Xem danh sách hồ sơ bệnh án")
        print("2. Thêm hồ sơ bệnh nhân mới")
        print("3. Cập nhật chẩn đoán theo Mã BN")
        print("4. Báo cáo phân loại theo độ tuổi")
        print("5. Thoát chương trình")
        print("==================================================")
        choice = input("Chọn chức năng (1-5): ").strip()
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
                print("Cảm ơn bác sĩ đã sử dụng hệ thống!")
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập từ 1 đến 5!")

main()