import pandas as pd
import math
import config

def calculate_gpa(row):
    """Tính điểm trung bình tất cả các môn để dùng làm tiêu chí ghép nhóm"""
    # Lấy danh sách tất cả các môn học từ config
    all_subjects = []
    for group in config.GROUPS.values():
        all_subjects.extend(group)
    
    # Lọc ra các môn có trong row và tính mean
    # pd.isna(row[sub]) kiểm tra xem có phải số thực không
    valid_scores = [row[sub] for sub in all_subjects if sub in row and not pd.isna(row[sub])] #list Comprehension(tạo danh sách nhanh)
    return sum(valid_scores) / len(valid_scores) if valid_scores else 0

def build_teams(input_csv=config.OUTPUT_FILE):
    print("-> Đang tiến hành ghép nhóm dự án (4 SV/Nhóm)...")

    df = pd.read_csv(input_csv)
    # Tính GPA cho từng sinh viên(dùng khi ghép lẻ)
    df["_GPA_Temp"] = df.apply(calculate_gpa, axis=1)
    
    final_teams = []      # Danh sách các nhóm đã chốt
    waiting_list = []     # Danh sách sinh viên lẻ

    # 1: Ghép các sinh viên cùng chuyên môn
    # Lấy danh sách các tên nhóm chuyên môn
    groups = df["Ten_Nhom_Chuyen_Mon"].unique()
    
    team_counter = 1
    
    for group_name in groups:
        # Lấy danh sách SV thuộc nhóm này
        sub_df = df[df["Ten_Nhom_Chuyen_Mon"] == group_name].copy()
        
        # Sắp xếp theo GPA giảm dần
        sub_df = sub_df.sort_values(by="_GPA_Temp", ascending=False)
        
        students = sub_df.to_dict('records')
        
        # Chia thành các chunk 4 người
        while len(students) >= 4:
            team_members = students[:4] # Lấy 4 bạn đầu
            students = students[4:]     # Xóa 4 bạn đó khỏi list
            
            # Lưu thông tin nhóm
            for member in team_members:
                member["Team_ID"] = f"Team_{team_counter:02d}"
                member["Team_Type"] = f"Thuần {group_name}"
                final_teams.append(member)
            
            team_counter += 1
            
        # Nếu còn dư (1, 2 hoặc 3 bạn), đẩy vào hàng chờ
        if students:
            waiting_list.extend(students)

    # 2: GHÉP HỖN HỢP (Xử lý hàng chờ)    
    if waiting_list:
        print(f"   (Có {len(waiting_list)} sinh viên lẻ cần ghép hỗn hợp...)")
        
        # Sắp xếp danh sách lẻ theo điểm từ cao xuống thấp
        waiting_list.sort(key=lambda x: x["_GPA_Temp"], reverse=True)
        
        while len(waiting_list) >= 4:
            team_members = waiting_list[:4]
            waiting_list = waiting_list[4:]
            
            # Tạo tên nhóm hỗn hợp
            skills = set([m["Ten_Nhom_Chuyen_Mon"] for m in team_members])
            mix_name = "Mix_" + "+".join([s.split(" ")[-1] for s in skills]) # Lấy từ cuối cho ngắn
            
            for member in team_members:
                member["Team_ID"] = f"Team_{team_counter:02d}"
                member["Team_Type"] = "Hỗn hợp (Đa kỹ năng)"
                final_teams.append(member)
            
            team_counter += 1

    # 3: XỬ LÝ SỐ DƯ CUỐI CÙNG (Case tổng số sinh viên không chia hết cho 4)
    # để tạo thành nhóm 5 người (tránh việc 1 người 1 nhóm)
    if waiting_list:
        print(f"   (Xử lý {len(waiting_list)} sinh viên cuối cùng vào các nhóm có sẵn...)")
        current_team_idx = team_counter - 1
        
        for member in waiting_list:
            target_team_id = f"Team_{current_team_idx:02d}"
            member["Team_ID"] = target_team_id
            member["Team_Type"] = "Hỗn hợp (Mở rộng)"
            final_teams.append(member)
            
            current_team_idx -= 1 

    # XUẤT FILE
    result_df = pd.DataFrame(final_teams)
    # Sắp xếp lại DataFrame theo cột Team_ID
    result_df = result_df.sort_values(by=["Team_ID", "Ma_SV"], ascending=[True, True])
    # Sắp xếp lại cột
    cols = ["Team_ID", "Team_Type", "Ma_SV", "Ten_Nhom_Chuyen_Mon", "_GPA_Temp"]
    # Thêm các cột điểm môn học nếu muốn giữ lại
    other_cols = [c for c in result_df.columns if c not in cols]
    result_df = result_df[cols + other_cols]
    
    output_filename = "Danh_Sach_Nhom_BTL.csv"
    result_df.to_csv(output_filename, index=False, encoding='utf-8-sig')
    print(f"Đã hoàn tất ghép nhóm! File: {output_filename}")
    
    return result_df