import pandas as pd
import config

def analyze_and_label_clusters(df):
    print("-> Đang phân tích đặc trưng và gán nhãn...")
    cluster_names = {} 
    # Tính trung bình điểm của từng cụm
    cluster_means = df.groupby("Cluster_ID").mean(numeric_only=True)

    for cluster_id in range(config.NUM_CLUSTERS):
        mean_scores = cluster_means.loc[cluster_id]
        
        # Tính điểm trung bình theo nhóm chuyên môn (Lấy từ config)
        score_ai = mean_scores[config.GROUPS["AI_DATA"]].mean()
        score_web = mean_scores[config.GROUPS["SOFTWARE_WEB"]].mean()
        score_sys = mean_scores[config.GROUPS["SYSTEM_NET"]].mean()
        score_base = mean_scores[config.GROUPS["FOUNDATION"]].mean()
        avg_total = mean_scores.mean()

        # LOGIC GÁN NHÃN
        label = "Không xác định"
        
        if avg_total < 5.5:
            label = "NHÓM YẾU CẦN HỖ TRỢ"
        else:
            scores = {
                "NHÓM AI/DỮ LIỆU": score_ai,
                "NHÓM PHẦN MỀM/WEB": score_web,
                "NHÓM HỆ THỐNG/MẠNG": score_sys,
                "NHÓM CƠ SỞ/NỀN TẢNG": score_base
            }
            label = max(scores, key=scores.get)

        cluster_names[cluster_id] = label
        print(f"   Cụm {cluster_id}: GPA={avg_total:.2f} -> Gán nhãn: {label}")

    return cluster_names, cluster_means