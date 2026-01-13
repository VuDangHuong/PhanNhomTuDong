import pandas as pd
import numpy as np
import random

subjects_config = {
    # Môn Cơ sở/Nền tảng
    "CSE281": "Cấu trúc dữ liệu và giải thuật",
    "CSE484": "Cơ sở dữ liệu",
    "CSE204": "Lập trình Python", 
    "CSE284": "Lập trình Java",
    
    # Nhóm AI/Dữ liệu
    "CSE445": "Học máy",
    "CSE492": "Trí tuệ nhân tạo",
    "CSE456": "Xử lý ảnh",
    
    # Nhóm Phần mềm/Web
    "CSE485": "Công nghệ Web",
    "CSE391": "Nền tảng phát triển Web",
    "CSE224": "Nguyên lý lập trình hướng đối tượng",
    "CSE441": "PT ứng dụng thiết bị di động",

    # Nhóm Hệ thống/Mạng
    "CSE489": "Mạng máy tính",
    "CSE387": "An toàn và bảo mật thông tin",
    "CSE311": "Linux và PM mã nguồn mở",
    "CSE480": "PT và TK hệ thống thông tin"
}

subject_codes = list(subjects_config.keys())

#HÀM SINH ĐIỂM THEO ĐỊNH HƯỚNG
def generate_score(mean, std_dev=1.0):
    """Sinh điểm ngẫu nhiên theo phân phối chuẩn, kẹp trong khoảng 0-10"""
    score = np.random.normal(mean, std_dev)
    score = round(score, 1)
    return max(0, min(10, score))

def create_student_profile(profile_type):
    scores = {}

    if profile_type == "GIOI_AI": 
        # Giỏi Toán, Python, AI, Học máy. Web/Mạng chỉ ở mức khá
        scores["CSE445"] = generate_score(9.0, 0.5) # Học máy
        scores["CSE492"] = generate_score(9.2, 0.4) # AI
        scores["CSE204"] = generate_score(8.8, 0.5) # Python
        scores["CSE281"] = generate_score(9.0, 0.5) # CTDL
        scores["CSE485"] = generate_score(7.0, 1.0) # Web (Khá thôi)
        scores["CSE489"] = generate_score(7.0, 1.0) # Mạng (Khá thôi)
        
    elif profile_type == "GIOI_WEB_APP":
        # Giỏi Java, Web, Mobile. AI/Toán bình thường
        scores["CSE485"] = generate_score(9.2, 0.4) # Web
        scores["CSE391"] = generate_score(8.8, 0.5) # Nền tảng Web
        scores["CSE441"] = generate_score(9.0, 0.5) # Mobile
        scores["CSE284"] = generate_score(9.0, 0.5) # Java
        scores["CSE445"] = generate_score(6.5, 1.0) # Học máy (Trung bình)
        scores["CSE492"] = generate_score(6.0, 1.0) # AI (Trung bình)

    elif profile_type == "GIOI_HE_THONG":
        # Giỏi Mạng, Linux, Bảo mật, CSDL
        scores["CSE489"] = generate_score(9.3, 0.4) # Mạng
        scores["CSE387"] = generate_score(9.0, 0.5) # Bảo mật
        scores["CSE311"] = generate_score(8.8, 0.6) # Linux
        scores["CSE484"] = generate_score(9.0, 0.5) # CSDL
        scores["CSE485"] = generate_score(6.0, 1.0) # Web (TB)
        
    elif profile_type == "DONG_DEU_KHA":
        # Học đều các môn, không môn nào quá cao, không quá thấp
        for code in subject_codes:
            scores[code] = generate_score(7.5, 0.5)

    else:
        # Điểm thấp đều
        for code in subject_codes:
            scores[code] = generate_score(5.0, 1.2)

    # Điền các môn còn lại (chưa được gán cụ thể ở trên) theo mức trung bình của nhóm
    base_mean = 8.0 if "GIOI" in profile_type else (7.0 if "KHA" in profile_type else 5.0)
    for code in subject_codes:
        if code not in scores:
            scores[code] = generate_score(base_mean, 1.0)
            
    return scores

data_list = []
# 20 SV AI, 30 SV Web, 20 SV Hệ thống, 20 SV Khá đều, 10 SV Yếu
profiles_distribution = (
    ["GIOI_AI"] * 20 + 
    ["GIOI_WEB_APP"] * 30 + 
    ["GIOI_HE_THONG"] * 20 + 
    ["DONG_DEU_KHA"] * 20 + 
    ["YEU"] * 13
)
random.shuffle(profiles_distribution)

for i in range(len(profiles_distribution)):
    sv_id = f"SV{i+1:03d}"
    profile = profiles_distribution[i]
    
    # Sinh điểm
    scores = create_student_profile(profile)
    
    # Tạo dòng dữ liệu
    row = {"Ma_SV": sv_id}
    row.update(scores)
    data_list.append(row)

#XUẤT RA FILE
df = pd.DataFrame(data_list)
# Sắp xếp lại cột cho đẹp (Mã SV đứng đầu)
column_order = ["Ma_SV"] + subject_codes
df = df[column_order]

print("Dữ liệu 5 sinh viên đầu tiên:")
print(df.head())

# Lưu file
df.to_csv("Dataset_103SV_Tu_Bang_Diem_That.csv", index=False, encoding='utf-8-sig')
print("\nĐã lưu file thành công: Dataset_103SV_Tu_Bang_Diem_That.csv")