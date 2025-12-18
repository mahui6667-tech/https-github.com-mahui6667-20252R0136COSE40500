import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

class Point3D:
    def __init__(self, x, y, z):
        self.x = x
        self.y = y
        self.z = z
    
    def to_array(self):
        return np.array([self.x, self.y, self.z, 1])
    
    @staticmethod
    def from_array(arr):
        return Point3D(arr[0], arr[1], arr[2])

class Transform3D:
    @staticmethod
    def translation_matrix(tx, ty, tz):
        """平移矩阵"""
        return np.array([
            [1, 0, 0, tx],
            [0, 1, 0, ty],
            [0, 0, 1, tz],
            [0, 0, 0, 1]
        ])
    
    @staticmethod
    def rotation_x_matrix(angle):
        """绕X轴旋转矩阵"""
        cos_a = np.cos(angle)
        sin_a = np.sin(angle)
        return np.array([
            [1, 0, 0, 0],
            [0, cos_a, -sin_a, 0],
            [0, sin_a, cos_a, 0],
            [0, 0, 0, 1]
        ])
    
    @staticmethod
    def rotation_y_matrix(angle):
        """绕Y轴旋转矩阵"""
        cos_a = np.cos(angle)
        sin_a = np.sin(angle)
        return np.array([
            [cos_a, 0, sin_a, 0],
            [0, 1, 0, 0],
            [-sin_a, 0, cos_a, 0],
            [0, 0, 0, 1]
        ])
    
    @staticmethod
    def rotation_z_matrix(angle):
        """绕Z轴旋转矩阵"""
        cos_a = np.cos(angle)
        sin_a = np.sin(angle)
        return np.array([
            [cos_a, -sin_a, 0, 0],
            [sin_a, cos_a, 0, 0],
            [0, 0, 1, 0],
            [0, 0, 0, 1]
        ])
    
    @staticmethod
    def scaling_matrix(sx, sy, sz):
        """缩放矩阵"""
        return np.array([
            [sx, 0, 0, 0],
            [0, sy, 0, 0],
            [0, 0, sz, 0],
            [0, 0, 0, 1]
        ])
    
    @staticmethod
    def perspective_projection(fov=60, aspect=1, near=0.1, far=100):
        """透视投影矩阵"""
        f = 1 / np.tan(np.radians(fov) / 2)
        return np.array([
            [f/aspect, 0, 0, 0],
            [0, f, 0, 0],
            [0, 0, (far+near)/(near-far), (2*far*near)/(near-far)],
            [0, 0, -1, 0]
        ])

class Cube:
    def __init__(self, size=1):
        self.vertices = [
            Point3D(-size, -size, -size),
            Point3D(size, -size, -size),
            Point3D(size, size, -size),
            Point3D(-size, size, -size),
            Point3D(-size, -size, size),
            Point3D(size, -size, size),
            Point3D(size, size, size),
            Point3D(-size, size, size)
        ]
        
        self.edges = [
            (0, 1), (1, 2), (2, 3), (3, 0),  # 底部
            (4, 5), (5, 6), (6, 7), (7, 4),  # 顶部
            (0, 4), (1, 5), (2, 6), (3, 7)   # 连接边
        ]
    
    def transform(self, matrix):
        """应用变换矩阵"""
        transformed_vertices = []
        for vertex in self.vertices:
            vec = vertex.to_array()
            transformed_vec = matrix @ vec
            transformed_vec /= transformed_vec[3]  # 透视除法
            transformed_vertices.append(Point3D.from_array(transformed_vec))
        
        return transformed_vertices
    
    def project_to_2d(self, vertices):
        """3D到2D投影"""
        projected = []
        for vertex in vertices:
            # 简单的正交投影，忽略z坐标
            projected.append((vertex.x, vertex.y))
        return projected

def plot_cube(cube, title="3D Cube"):
    """绘制立方体"""
    fig = plt.figure(figsize=(10, 8))
    
    # 3D图
    ax1 = fig.add_subplot(121, projection='3d')
    
    # 提取顶点坐标
    xs = [v.x for v in cube.vertices]
    ys = [v.y for v in cube.vertices]
    zs = [v.z for v in cube.vertices]
    
    # 绘制顶点
    ax1.scatter(xs, ys, zs, c='r', marker='o')
    
    # 绘制边
    for edge in cube.edges:
        v1 = cube.vertices[edge[0]]
        v2 = cube.vertices[edge[1]]
        ax1.plot([v1.x, v2.x], [v1.y, v2.y], [v1.z, v2.z], 'b')
    
    ax1.set_xlabel('X')
    ax1.set_ylabel('Y')
    ax1.set_zlabel('Z')
    ax1.set_title(title + " (3D)")
    
    # 2D投影图
    ax2 = fig.add_subplot(122)
    projected = cube.project_to_2d(cube.vertices)
    
    for edge in cube.edges:
        x_vals = [projected[edge[0]][0], projected[edge[1]][0]]
        y_vals = [projected[edge[0]][1], projected[edge[1]][1]]
        ax2.plot(x_vals, y_vals, 'b')
    
    ax2.scatter([p[0] for p in projected], [p[1] for p in projected], c='r')
    ax2.set_aspect('equal')
    ax2.set_xlabel('X')
    ax2.set_ylabel('Y')
    ax2.set_title(title + " (2D Projection)")
    
    plt.tight_layout()
    plt.show()

# 使用示例
print("=== 3D图形变换示例 ===")

# 创建初始立方体
cube = Cube(size=0.5)

# 应用旋转
angle = np.radians(45)  # 45度
rotation_matrix = Transform3D.rotation_y_matrix(angle) @ Transform3D.rotation_x_matrix(angle/2)

# 创建变换后的立方体副本
transformed_cube = Cube(size=0.5)
transformed_vertices = transformed_cube.transform(rotation_matrix)
transformed_cube.vertices = [Point3D.from_array(v) for v in transformed_vertices]

print("原始立方体顶点:")
for i, vertex in enumerate(cube.vertices):
    print(f"V{i}: ({vertex.x:.2f}, {vertex.y:.2f}, {vertex.z:.2f})")

print("\n旋转后的立方体顶点:")
for i, vertex in enumerate(transformed_cube.vertices):
    print(f"V{i}: ({vertex.x:.2f}, {vertex.y:.2f}, {vertex.z:.2f})")

# 注意：实际绘图需要matplotlib，这里仅展示数据
print("\n图形数据已计算完成。如果要查看可视化效果，请取消注释绘图代码。")

# 取消以下注释以查看图形
# plot_cube(cube, "Original Cube")
# plot_cube(transformed_cube, "Rotated Cube")