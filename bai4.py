patient_records = [
    "BN001-Nguyen Van A-1985-Viem Phoi",
    "BN002-Tran Thi B-1990-Sot Xuat Huyet",
    "BN003-Le Van C-2015-Viem Phe Quan"
]

def find_patient_index(records, patient_id):
    for i in range(len(records)):
        parts = records[i].split('-')
        if parts[0] == patient_id:
            return i
    return -1

def display_records(records):
    if not records:
        print("\nHệ thống hiện chưa có hồ sơ nào.")
        return
    
    print("\n--- DANH SÁCH BỆNH NHÂN --------------------------------------------------")
    for idx, item in enumerate(records, 1):
        parts = item.split('-')
        print(f"{idx}. [{parts[0]}] {parts[1]:<16} | Năm sinh: {parts[2]} | Chẩn đoán: {parts[3]}")
    print("--------------------------------------------------------------------------")

def add_patient(records):
    print("\n--- THÊM HỒ SƠ BỆNH NHÂN MỚI ---")
    
    patient_id = input("Nhập mã bệnh nhân: ").strip().upper()
    if find_patient_index(records, patient_id) != -1:
        print("\nMã bệnh nhân đã tồn tại!")
        return

    name_input = input("Nhập tên bệnh nhân: ").strip()
    name_clean = name_input.replace('-', ' ')
    patient_name = name_clean.title()

    year_input = input("Nhập năm sinh: ").strip()
    current_year = 2026
    
    if not year_input.isdigit() or not (1900 <= int(year_input) <= current_year):
        print("\nNăm sinh không hợp lệ, vui lòng nhập lại!")
        return

    diag_input = input("Nhập chẩn đoán: ").strip()
    diag_clean = diag_input.replace('-', ' ')
    diagnosis = diag_clean.capitalize()

    new_record = "-".join([patient_id, patient_name, year_input, diagnosis])
    records.append(new_record)
    print("\nThêm hồ sơ bệnh nhân thành công!")
    print(f"Sau khi chuẩn hóa, dữ liệu được lưu là:\n{new_record}")

def update_diagnosis(records):
    print("\n--- CẬP NHẬT CHẨN ĐOÁN THEO MÃ BN ---")
    patient_id = input("Nhập mã bệnh nhân cần cập nhật: ").strip().upper()
    
    idx = find_patient_index(records, patient_id)
    if idx == -1:
        print(f"\nKhông tìm thấy bệnh nhân mang mã {patient_id}!")
        return
        
    parts = records[idx].split('-')
    print(f"\nTTìm thấy bệnh nhân: {parts[1]}")
    print(f"Chẩn đoán hiện tại: {parts[3]}")
    
    new_diag_input = input("Nhập chẩn đoán mới: ").strip()
    new_diag_clean = new_diag_input.replace('-', ' ')
    new_diagnosis = new_diag_clean.capitalize()
    
    parts[3] = new_diagnosis
    records[idx] = "-".join(parts)
    print("\nCập nhật chẩn đoán thành công!")

def generate_age_report(records):
    print("\n--- BÁO CÁO PHÂN LOẠI THEO ĐỘ TUỔI ---")
    tre_em = 0
    truong_thanh = 0
    cao_tuoi = 0
    current_year = 2026
    
    for item in records:
        parts = item.split('-')
        birth_year = int(parts[2])
        age = current_year - birth_year
        
        if age < 16:
            tre_em += 1
        elif 16 <= age <= 60:
            truong_thanh += 1
        else:
            cao_tuoi += 1
            
    print(f"Trẻ em: {tre_em} bệnh nhân")
    print(f"Trưởng thành: {truong_thanh} bệnh nhân")
    print(f"Người cao tuổi: {cao_tuoi} bệnh nhân")
    print("--------------------------------------")

    while True:
        print("\n===== HỆ THỐNG QUẢN LÝ BỆNH ÁN RIKKEI HOSPITAL =====")
        print("1. Xem danh sách hồ sơ bệnh án")
        print("2. Thêm hồ sơ bệnh nhân mới")
        print("3. Cập nhật chẩn đoán theo Mã BN")
        print("4. Báo cáo phân loại theo độ tuổi")
        print("5. Thoát chương trình")
        print("==================================================")
        
        choice = input("Chọn chức năng (1-5): ").strip()
        match choice:
            case '1':
                display_records(patient_records)
            case '2':
                add_patient(patient_records)
            case  '3':
                update_diagnosis(patient_records)
            case '4':
                generate_age_report(patient_records)
            case'5':
                print("\nCảm ơn bác sĩ đã sử dụng hệ thống!")
                break
            case _:
                print("\nLựa chọn không hợp lệ, vui lòng nhập lại từ 1-5!")

