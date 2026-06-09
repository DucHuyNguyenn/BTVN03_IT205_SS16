patients = [
	["BN001", "Nguyen Van A", "Nam", "Viem Phoi"],
	["BN002", "Tran Thi B", "Nu", "Sot Xuat Huyet"]
]

# check mã bệnh nhân
def id_check(id :str ,patients) -> str:
    while True:
        for p in patients:
            if("BN"+id) == p[0]:
                print("Mã bệnh nhân đã tồn tại trong hệ thống, vui lòng kiểm tra lại!")
                continue
            else:
                return "BN"+id
        
        if len("BN"+id) > 5:
            print("Quá dài vui lòng nhập lại từ 1 - 999")
        else:
            return "BN"+id
        if not id.isdigit():
            print("Chỉ được nhập số thôi ")
            continue
        else:
            return "BN"+id   
# check giới tính
def gender_check():
    gender = input("Nhập Giới tính")
    
    if gender.strip().lower().capitalize() not in("Male","Female"):
         print("Không xác định")
         return None
    else:
        return gender
# check name
def name_check():
    name = input("Nhập tên")
    while True:
        if not name.isalpha():
            print("Nhập lại")
        else:
            return name
# diagnmose check
def diagnose_check():
    while True:
        diag = input("Nhập chẫn đoán")
        if len(diag) == 0:
            print("Không được để trống")
            continue
        if not diag.isalpha():
            print("Chỉ được mỗi chữ")
            continue
        else:
            return diag
def ad_patient(patients):
    id = input("Nhập ID vô")
    id_result = id_check(id.strip(),patients)
    name = name_check()
    gender = gender_check()
    diag = diagnose_check()
    new_patient = []

    new_patient.append(id_result)
    new_patient.append(name)
    new_patient.append(gender)
    new_patient.append(diag)
    return new_patient




    

    


        