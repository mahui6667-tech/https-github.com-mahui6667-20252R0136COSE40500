import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import make_blobs

class KMeans:
    def __init__(self, n_clusters=3, max_iter=100, random_state=42):
        self.n_clusters = n_clusters
        self.max_iter = max_iter
        self.random_state = random_state
        self.centroids = None
        self.labels = None
        self.inertia = None
    
    def initialize_centroids(self, X):
        """初始化质心"""
        np.random.seed(self.random_state)
        random_idx = np.random.permutation(X.shape[0])
        centroids = X[random_idx[:self.n_clusters]]
        return centroids
    
    def compute_distance(self, X, centroids):
        """计算每个点到质心的距离"""
        distances = np.zeros((X.shape[0], self.n_clusters))
        for i, centroid in enumerate(centroids):
            distances[:, i] = np.linalg.norm(X - centroid, axis=1)
        return distances
    
    def find_closest_centroid(self, distances):
        """找到最近的质心"""
        return np.argmin(distances, axis=1)
    
    def compute_centroids(self, X, labels):
        """重新计算质心"""
        centroids = np.zeros((self.n_clusters, X.shape[1]))
        for i in range(self.n_clusters):
            points = X[labels == i]
            if len(points) > 0:
                centroids[i] = np.mean(points, axis=0)
        return centroids
    
    def compute_inertia(self, X, labels, centroids):
        """计算惯性（簇内平方和）"""
        inertia = 0
        for i in range(self.n_clusters):
            points = X[labels == i]
            if len(points) > 0:
                inertia += np.sum(np.linalg.norm(points - centroids[i], axis=1) ** 2)
        return inertia
    
    def fit(self, X):
        """训练K-means模型"""
        # 初始化质心
        self.centroids = self.initialize_centroids(X)
        
        for iteration in range(self.max_iter):
            # 计算距离并分配标签
            distances = self.compute_distance(X, self.centroids)
            self.labels = self.find_closest_centroid(distances)
            
            # 重新计算质心
            new_centroids = self.compute_centroids(X, self.labels)
            
            # 检查收敛
            if np.allclose(self.centroids, new_centroids):
                print(f"Converged at iteration {iteration}")
                break
            
            self.centroids = new_centroids
        
        # 计算最终惯性
        self.inertia = self.compute_inertia(X, self.labels, self.centroids)
        
        return self
    
    def predict(self, X):
        """预测新数据点的簇"""
        distances = self.compute_distance(X, self.centroids)
        return self.find_closest_centroid(distances)
    
    def fit_predict(self, X):
        """训练并预测"""
        self.fit(X)
        return self.labels

def visualize_clusters(X, labels, centroids, title="K-means Clustering"):
    """可视化聚类结果"""
    plt.figure(figsize=(10, 6))
    
    # 绘制数据点
    scatter = plt.scatter(X[:, 0], X[:, 1], c=labels, cmap='viridis', 
                         alpha=0.6, edgecolors='k', s=50)
    
    # 绘制质心
    plt.scatter(centroids[:, 0], centroids[:, 1], c='red', 
                marker='X', s=200, edgecolors='k', linewidth=2, label='Centroids')
    
    plt.xlabel('Feature 1')
    plt.ylabel('Feature 2')
    plt.title(title)
    plt.colorbar(scatter, label='Cluster')
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.show()

def elbow_method(X, max_clusters=10):
    """肘部法则确定最佳K值"""
    inertias = []
    k_range = range(1, max_clusters + 1)
    
    for k in k_range:
        kmeans = KMeans(n_clusters=k, max_iter=100)
        kmeans.fit(X)
        inertias.append(kmeans.inertia)
    
    # 绘制肘部图
    plt.figure(figsize=(10, 6))
    plt.plot(k_range, inertias, 'bo-')
    plt.xlabel('Number of clusters (k)')
    plt.ylabel('Inertia')
    plt.title('Elbow Method for Optimal k')
    plt.grid(True, alpha=0.3)
    plt.show()
    
    return inertias

# 使用示例
print("=== K-means聚类算法示例 ===")

# 生成模拟数据
X, y_true = make_blobs(n_samples=300, centers=4, 
                       cluster_std=0.60, random_state=0)
print(f"Data shape: {X.shape}")
print(f"True number of clusters: {len(np.unique(y_true))}")

# 使用肘部法则确定最佳K值
print("\n=== 肘部法则分析 ===")
inertias = elbow_method(X, max_clusters=10)

# 手动选择K=4进行聚类
print("\n=== K-means聚类 (K