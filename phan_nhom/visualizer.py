import matplotlib.pyplot as plt
from math import pi
import pandas as pd

def plot_radar_chart(df_means, cluster_names):
    categories = list(df_means.columns)
    N = len(categories)
    
    # Góc vẽ
    angles = [n / float(N) * 2 * pi for n in range(N)]
    angles += angles[:1]
    
    plt.figure(figsize=(12, 10))
    ax = plt.subplot(111, polar=True)
    
    # 1. Vẽ trục và nhãn trục rõ hơn
    plt.xticks(angles[:-1], categories, color='black', size=10, weight='bold')
    ax.set_rlabel_position(0)
    plt.yticks([2,4,6,8,10], ["2","4","6","8","10"], color="grey", size=8)
    plt.ylim(0,10)
    

    custom_colors = ['#E74C3C', '#3498DB', '#2ECC71', '#9B59B6', '#F39C12']
    
    # Duyệt và vẽ từng nhóm
    for i, (cluster_id, name) in enumerate(cluster_names.items()):
        values = df_means.loc[cluster_id].values.flatten().tolist()
        values += values[:1]

        col = custom_colors[i % len(custom_colors)]
        
        # Hiển thị
        ax.plot(angles, values, linewidth=2, linestyle='solid', label=name, color=col, marker='o', markersize=4)
        
        # alpha=0.25: Độ màu để dễ phân biệt vùng
        ax.fill(angles, values, color=col, alpha=0.25)

    plt.title('Biểu đồ Năng lực các Nhóm Sinh viên', size=18, weight='bold', y=1.1)
    
    # 2.Chú thích
    plt.legend(loc='upper left', bbox_to_anchor=(1.1, 1), fontsize=10, title="Chú thích nhóm")
    
    plt.tight_layout() # Tự động căn chỉnh lề
    plt.savefig('Bieu_do_Radar_Phan_Cum.png', dpi=300) # dpi=300 để ảnh nét
    print("-> Đã lưu biểu đồ Radar (Bản đẹp): Bieu_do_Radar_Phan_Cum.png")
    # plt.show()

def plot_bar_chart(df):
    stats = df["Ten_Nhom_Chuyen_Mon"].value_counts()
    print("\n--- THỐNG KÊ SỐ LƯỢNG ---")
    print(stats)

    plt.figure(figsize=(10, 6))
    stats.plot(kind='bar', color=['#3498db', '#e74c3c', '#2ecc71', '#f1c40f', '#9b59b6'])
    plt.title("Phân bố Sinh viên vào các Nhóm Chuyên môn")
    plt.xlabel("Nhóm Năng lực")
    plt.ylabel("Số lượng Sinh viên")
    plt.xticks(rotation=15)
    plt.tight_layout()
    plt.show()