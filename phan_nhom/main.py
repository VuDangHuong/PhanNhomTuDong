import config
import data_loader
import model
import analysis
import visualizer
import team_builder
def main():
    #Tải dữ liệu
    df, X, _ = data_loader.load_data()

    #Chạy thuật toán K-Means
    clusters = model.run_kmeans(X)
    df["Cluster_ID"] = clusters

    #Phân tích và Gán nhãn
    cluster_names, cluster_means = analysis.analyze_and_label_clusters(df)
    
    # Map tên nhóm vào DataFrame
    df["Ten_Nhom_Chuyen_Mon"] = df["Cluster_ID"].map(cluster_names)

    #Xuất báo cáo Excel
    df.to_csv(config.OUTPUT_FILE, index=False, encoding='utf-8-sig')
    
    final_list = df[["Ma_SV", "Ten_Nhom_Chuyen_Mon", "CSE445", "CSE485", "CSE489"]]
    final_list.to_csv(config.FINAL_LIST_FILE, index=False, encoding='utf-8-sig')
    print(f"-> Đã xuất file báo cáo: {config.OUTPUT_FILE}")

    # Vẽ biểu đồ
    visualizer.plot_radar_chart(cluster_means, cluster_names)
    visualizer.plot_bar_chart(df)

    #GHÉP NHÓM
    print("\n--- BẮT ĐẦU GHÉP NHÓM DỰ ÁN ---")
    team_builder.build_teams() #Gọi hàm ghép nhóm
if __name__ == "__main__":
    main()