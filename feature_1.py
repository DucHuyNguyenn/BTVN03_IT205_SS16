patients = [
	["BN001", "Nguyen Van A", "Nam", "Viem Phoi"],
	["BN002", "Tran Thi B", "Nu", "Sot Xuat Huyet"]
]

def display_patients(patients):
    while True: 
        if len(patients) == 0:
            print("Danh sách rỗng")
            break
        else:
            print("----- DANH SÁCH BỆNH NHÂN ĐANG ĐIỀU TRỊ -----")
            for index,patient in enumerate(patients,start=1):
                print(f"{index}. Mã: {patient[0]:<10} | Tên: {patient[1]:<20} | Giới tính: {patient[2]:<5} | Bệnh: {patient[3]}")
            break



display_patients(patients)