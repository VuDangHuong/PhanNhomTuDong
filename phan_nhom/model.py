from sklearn.cluster import KMeans
import config

def run_kmeans(X):
    print(f"-> Đang chạy K-Means với k={config.NUM_CLUSTERS}...")
    kmeans = KMeans(n_clusters=config.NUM_CLUSTERS, random_state=42, n_init=10)
    clusters = kmeans.fit_predict(X)
    return clusters