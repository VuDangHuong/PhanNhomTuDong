INPUT_FILE = "Create_data/Dataset_103SV_Tu_Bang_Diem_That.csv"
OUTPUT_FILE = "Ket_Qua_Phan_Cum_Sinh_Vien.csv"
FINAL_LIST_FILE = "Danh_Sach_Phan_Nhom_Final.csv"
# Cấu hình nhóm môn học
GROUPS = {
    "AI_DATA": ["CSE445", "CSE492", "CSE456", "CSE204"], 
    "SOFTWARE_WEB": ["CSE485", "CSE391", "CSE284", "CSE224", "CSE441"],
    "SYSTEM_NET": ["CSE489", "CSE387", "CSE311", "CSE480"],
    "FOUNDATION": ["CSE281", "CSE484"]
}
# Số lượng cụm
NUM_CLUSTERS = 5