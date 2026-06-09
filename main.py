patients = [
    ["BN001", "Nguyen Van A", "Nam", "Viem Phoi"],
    ["BN002", "Tran Thi B", "Nu", "Sot Xuat Huyet"]
]


# ==========================
# CHỨC NĂNG 1: HIỂN THỊ
# ==========================
def display_patients(patient_list):

    if len(patient_list) == 0:
        print("Danh sách bệnh nhân đang trống!")
        return

    print("\n----- DANH SÁCH BỆNH NHÂN ĐANG ĐIỀU TRỊ -----")

    for index, patient in enumerate(patient_list, start=1):
        print(
            f"{index}. Mã: {patient[0]:<8} | "
            f"Tên: {patient[1]:<20} | "
            f"Giới tính: {patient[2]:<5} | "
            f"Bệnh: {patient[3]}"
        )


# ==========================
# HÀM KIỂM TRA MÃ BN
# ==========================
def id_check(id, patient_list):

    if not id.isdigit():
        print("Mã bệnh nhân chỉ được chứa số!")
        return None

    if len(id) > 3:
        print("Quá dài, vui lòng nhập từ 1 - 999!")
        return None

    patient_id = "BN" + id.zfill(3)

    for patient in patient_list:
        if patient[0] == patient_id:
            print("Mã bệnh nhân đã tồn tại trong hệ thống!")
            return None

    return patient_id


# ==========================
# HÀM KIỂM TRA TÊN
# ==========================
def name_check():

    while True:

        name = input("Nhập tên bệnh nhân: ").strip()

        if name == "":
            print("Tên bệnh nhân không được để trống!")
            continue

        return " ".join(name.split()).title()


# ==========================
# HÀM KIỂM TRA GIỚI TÍNH
# ==========================
def gender_check():

    while True:

        gender = input("Nhập giới tính (Nam/Nu): ").strip().title()

        if gender not in ("Nam", "Nu"):
            print("Giới tính chỉ được nhập Nam hoặc Nu!")
            continue

        return gender


# ==========================
# HÀM KIỂM TRA CHẨN ĐOÁN
# ==========================
def diagnose_check():

    while True:

        diagnose = input("Nhập chẩn đoán bệnh: ").strip()

        if diagnose == "":
            print("Chẩn đoán bệnh không được để trống!")
            continue

        return " ".join(diagnose.split()).title()


# ==========================
# CHỨC NĂNG 2: THÊM BN
# ==========================
def add_patient(patient_list):

    print("\n----- TIẾP NHẬN BỆNH NHÂN MỚI -----")

    while True:

        id = input("Nhập mã bệnh nhân (phần số): ").strip()

        patient_id = id_check(id, patient_list)

        if patient_id:
            break

    name = name_check()
    gender = gender_check()
    diagnose = diagnose_check()

    patient_list.append(
        [
            patient_id,
            name,
            gender,
            diagnose
        ]
    )

    print("Tiếp nhận bệnh nhân thành công!")


# ==========================
# HÀM TÌM INDEX BN
# ==========================
def find_patient_index(patient_list, patient_id):

    patient_id = patient_id.strip().upper()

    for index, patient in enumerate(patient_list):

        if patient[0].strip().upper() == patient_id:
            return index

    return -1


# ==========================
# CHỨC NĂNG 3: CẬP NHẬT
# ==========================
def update_diagnosis(patient_list):

    print("\n----- CẬP NHẬT CHẨN ĐOÁN BỆNH -----")

    patient_id = input(
        "Nhập mã bệnh nhân cần cập nhật: "
    ).strip().upper()

    if patient_id == "":
        print("Mã bệnh nhân không được để trống!")
        return

    index = find_patient_index(patient_list, patient_id)

    if index == -1:
        print(f"Không tìm thấy hồ sơ mang mã {patient_id}!")
        return

    print(f"Tìm thấy bệnh nhân: {patient_list[index][1]}")
    print(f"Chẩn đoán hiện tại: {patient_list[index][3]}")

    new_diagnosis = input(
        "Nhập chẩn đoán mới: "
    ).strip()

    if new_diagnosis == "":
        print("Chẩn đoán bệnh không được để trống!")
        return

    patient_list[index][3] = " ".join(
        new_diagnosis.split()
    ).title()

    print("Cập nhật chẩn đoán bệnh thành công!")


# ==========================
# CHỨC NĂNG 4: TÌM KIẾM
# ==========================
def search_by_disease(patient_list):

    print("\n----- TÌM KIẾM BỆNH NHÂN THEO TÊN BỆNH -----")

    keyword = input(
        "Nhập từ khóa tên bệnh: "
    ).strip()

    if keyword == "":
        print("Từ khóa tìm kiếm không được để trống!")
        return

    count = 0

    print("\nKết quả tìm kiếm:")

    for patient in patient_list:

        if keyword.lower() in patient[3].lower():

            count += 1

            print(
                f"{count}. Mã: {patient[0]} | "
                f"Tên: {patient[1]} | "
                f"Giới tính: {patient[2]} | "
                f"Bệnh: {patient[3]}"
            )

    if count == 0:
        print("Không tìm thấy bệnh nhân nào phù hợp.")

    print(
        f"\nCó tổng cộng {count} bệnh nhân mắc bệnh liên quan đến '{keyword}'."
    )


# ==========================
# MENU CHÍNH
# ==========================
def main():

    while True:

        print("""
===== HỆ THỐNG QUẢN LÝ BỆNH NHÂN RIKKEI =====

1. Hiển thị danh sách bệnh nhân
2. Tiếp nhận bệnh nhân mới
3. Cập nhật chẩn đoán bệnh theo mã BN
4. Tìm kiếm và thống kê theo tên bệnh
5. Thoát chương trình

===========================================
""")

        choice = input("Nhập lựa chọn của bạn: ").strip()

        match choice:

            case "1":
                display_patients(patients)

            case "2":
                add_patient(patients)

            case "3":
                update_diagnosis(patients)

            case "4":
                search_by_disease(patients)

            case "5":
                print("Cảm ơn bác sĩ đã sử dụng hệ thống!")
                break

            case _:
                print("Vui lòng nhập từ 1 đến 5!")


main()