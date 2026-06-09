patients = [
    ["BN001", "Nguyen Van A", "Nam", "Viem Phoi"],
    ["BN002", "Tran Thi B", "Nu", "Sot Xuat Huyet"]
]


# Hàm tìm vị trí bệnh nhân theo mã BN
def find_patient_index(patient_list, patient_id):

    patient_id = patient_id.strip().upper()

    for index, patient in enumerate(patient_list):

        if patient[0].strip().upper() == patient_id:
            return index

    return -1


# Hàm cập nhật chẩn đoán bệnh
def update_diagnosis(patient_list):

    print("\n----- CẬP NHẬT CHẨN ĐOÁN BỆNH -----")

    patient_id = input("Nhập mã bệnh nhân cần cập nhật: ").strip().upper()

    if patient_id == "":
        print("Mã bệnh nhân không được để trống!")
        return

    index = find_patient_index(patient_list, patient_id)

    if index == -1:
        print(f"Không tìm thấy hồ sơ mang mã {patient_id}!")
        return

    print(f"Tìm thấy bệnh nhân: {patient_list[index][1]}")
    print(f"Chẩn đoán hiện tại: {patient_list[index][3]}")

    new_diagnosis = input("Nhập chẩn đoán mới: ").strip().title()

    if new_diagnosis == "":
        print("Chẩn đoán bệnh không được để trống!")
        return

    patient_list[index][3] = new_diagnosis

    print("Cập nhật chẩn đoán bệnh thành công!")


update_diagnosis(patients)

print(patients)