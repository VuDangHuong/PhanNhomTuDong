# data_loader.py
import pandas as pd
import sys
import config

def load_data():
    try:
        df = pd.read_csv(config.INPUT_FILE)
        print("-> Đã tải dữ liệu thành công!")
        
        # Tách cột Mã SV và Dữ liệu điểm
        student_ids = df["Ma_SV"]
        X = df.drop(columns=["Ma_SV"])
        
        return df, X, student_ids
    except FileNotFoundError:
        print(f"Lỗi: Không tìm thấy file {config.INPUT_FILE}. Hãy chạy code sinh dữ liệu trước!")
        sys.exit()