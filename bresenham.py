import matplotlib.pyplot as plt
import numpy as np


class BresenhamCircle:
    
    def __init__(self, center_x, center_y, radius):
        self.center_x = center_x
        self.center_y = center_y
        self.radius = radius
        self.points = []
    
    def plot_circle_points(self, x, y):
        cx, cy = self.center_x, self.center_y
        self.points.extend([
            (cx + x, cy + y),
            (cx - x, cy + y),
            (cx + x, cy - y),
            (cx - x, cy - y),
            (cx + y, cy + x),
            (cx - y, cy + x),
            (cx + y, cy - x),
            (cx - y, cy - x),
        ])
    
    def draw_circle(self):
        x = 0
        y = self.radius
        p = 3 - 2 * self.radius
        self.plot_circle_points(x, y)
        
        while x <= y:
            x += 1
            if p < 0:
                # Mid-point berada di dalam lingkaran
                # Pilih pixel E (East)
                p = p + 4 * x + 6
            else:
                # Mid-point berada di luar lingkaran
                # Pilih pixel SE (South-East)
                y -= 1
                p = p + 4 * (x - y) + 10
            
            # Plot 8 titik simetris
            self.plot_circle_points(x, y)
        
        return self.points
    
    def visualize(self, show_grid=True, figsize=(10, 10)):
        """
        Visualisasi lingkaran menggunakan matplotlib.
        
        Args:
            show_grid (bool): Tampilkan grid atau tidak
            figsize (tuple): Ukuran figure
        """
        if not self.points:
            self.draw_circle()
        
        # Extract koordinat x dan y
        x_coords = [point[0] for point in self.points]
        y_coords = [point[1] for point in self.points]
        
        # Buat plot
        plt.figure(figsize=figsize)
        plt.scatter(x_coords, y_coords, c='blue', s=20, marker='s')
        plt.scatter(self.center_x, self.center_y, c='red', s=100, marker='x', 
                   linewidths=3, label='Pusat')
        
        # Setting plot
        plt.axis('equal')
        plt.grid(show_grid, alpha=0.3)
        plt.xlabel('X', fontsize=12)
        plt.ylabel('Y', fontsize=12)
        plt.title(f'Bresenham Circle Algorithm\nPusat: ({self.center_x}, {self.center_y}), Radius: {self.radius}', 
                 fontsize=14, fontweight='bold')
        plt.legend()
        
        # Set limits dengan padding
        padding = self.radius + 5
        plt.xlim(self.center_x - padding, self.center_x + padding)
        plt.ylim(self.center_y - padding, self.center_y + padding)
        
        plt.tight_layout()
        plt.show()
    
    def get_stats(self):
        """
        Mendapatkan statistik tentang lingkaran yang digambar.
        
        Returns:
            dict: Informasi statistik lingkaran
        """
        if not self.points:
            self.draw_circle()
        
        return {
            'center': (self.center_x, self.center_y),
            'radius': self.radius,
            'total_points': len(self.points),
            'unique_points': len(set(self.points)),
            'circumference_approximation': 2 * np.pi * self.radius,
            'area': np.pi * self.radius ** 2
        }


def draw_multiple_circles(circles_params, figsize=(12, 12)):
    """
    Menggambar beberapa lingkaran sekaligus.
    
    Args:
        circles_params (list): List of tuples (center_x, center_y, radius)
        figsize (tuple): Ukuran figure
    """
    plt.figure(figsize=figsize)
    
    colors = plt.cm.rainbow(np.linspace(0, 1, len(circles_params)))
    
    for i, (cx, cy, r) in enumerate(circles_params):
        circle = BresenhamCircle(cx, cy, r)
        points = circle.draw_circle()
        
        x_coords = [point[0] for point in points]
        y_coords = [point[1] for point in points]
        
        plt.scatter(x_coords, y_coords, c=[colors[i]], s=15, marker='s',
                   label=f'Circle {i+1}: r={r}')
        plt.scatter(cx, cy, c='black', s=50, marker='x', linewidths=2)
    
    plt.axis('equal')
    plt.grid(True, alpha=0.3)
    plt.xlabel('X', fontsize=12)
    plt.ylabel('Y', fontsize=12)
    plt.title('Multiple Circles using Bresenham Algorithm', fontsize=14, fontweight='bold')
    plt.legend()
    plt.tight_layout()
    plt.show()


def main():
    """
    Fungsi utama untuk demonstrasi algoritma Bresenham Circle.
    """
    print("=" * 60)
    print("IMPLEMENTASI ALGORITMA BRESENHAM UNTUK LINGKARAN")
    print("=" * 60)
    print()
    
    # Buat figure dengan 5 subplot
    fig = plt.figure(figsize=(16, 12))
    
    # Contoh 1: Lingkaran tunggal
    print("Contoh 1: Menggambar satu lingkaran")
    print("-" * 60)
    circle1 = BresenhamCircle(center_x=50, center_y=50, radius=20)
    points1 = circle1.draw_circle()
    
    stats1 = circle1.get_stats()
    print(f"Pusat: {stats1['center']}")
    print(f"Radius: {stats1['radius']}")
    print(f"Total titik yang digambar: {stats1['total_points']}")
    print(f"Titik unik: {stats1['unique_points']}")
    print(f"Keliling (approx): {stats1['circumference_approximation']:.2f}")
    print(f"Luas: {stats1['area']:.2f}")
    print()
    
    ax1 = plt.subplot(2, 3, 1)
    x_coords = [point[0] for point in points1]
    y_coords = [point[1] for point in points1]
    ax1.scatter(x_coords, y_coords, c='blue', s=20, marker='s')
    ax1.scatter(circle1.center_x, circle1.center_y, c='red', s=100, marker='x', linewidths=3)
    ax1.set_aspect('equal')
    ax1.grid(True, alpha=0.3)
    ax1.set_title(f'Contoh 1: Radius {circle1.radius}', fontweight='bold')
    ax1.set_xlabel('X')
    ax1.set_ylabel('Y')
    
    print("Contoh 2: Menggambar lingkaran dengan radius kecil")
    print("-" * 60)
    circle2 = BresenhamCircle(center_x=30, center_y=30, radius=5)
    points2 = circle2.draw_circle()
    stats2 = circle2.get_stats()
    print(f"Radius: {stats2['radius']}, Total titik: {stats2['total_points']}")
    
    ax2 = plt.subplot(2, 3, 2)
    x_coords = [point[0] for point in points2]
    y_coords = [point[1] for point in points2]
    ax2.scatter(x_coords, y_coords, c='green', s=30, marker='s')
    ax2.scatter(circle2.center_x, circle2.center_y, c='red', s=100, marker='x', linewidths=3)
    ax2.set_aspect('equal')
    ax2.grid(True, alpha=0.3)
    ax2.set_title(f'Contoh 2: Radius {circle2.radius} (Kecil)', fontweight='bold')
    ax2.set_xlabel('X')
    ax2.set_ylabel('Y')
    
    print("Contoh 3: Menggambar lingkaran dengan radius besar")
    print("-" * 60)
    circle3 = BresenhamCircle(center_x=100, center_y=100, radius=50)
    points3 = circle3.draw_circle()
    stats3 = circle3.get_stats()
    print(f"Radius: {stats3['radius']}, Total titik: {stats3['total_points']}")
    
    ax3 = plt.subplot(2, 3, 3)
    x_coords = [point[0] for point in points3]
    y_coords = [point[1] for point in points3]
    ax3.scatter(x_coords, y_coords, c='purple', s=10, marker='s')
    ax3.scatter(circle3.center_x, circle3.center_y, c='red', s=100, marker='x', linewidths=3)
    ax3.set_aspect('equal')
    ax3.grid(True, alpha=0.3)
    ax3.set_title(f'Contoh 3: Radius {circle3.radius} (Besar)', fontweight='bold')
    ax3.set_xlabel('X')
    ax3.set_ylabel('Y')
    
    print("Contoh 4: Menggambar beberapa lingkaran konsentris")
    print("-" * 60)
    circles = [
        (50, 50, 10),
        (50, 50, 20),
        (50, 50, 30),
        (50, 50, 40),
    ]
    
    ax4 = plt.subplot(2, 3, 4)
    colors = plt.cm.rainbow(np.linspace(0, 1, len(circles)))
    for i, (cx, cy, r) in enumerate(circles):
        circle = BresenhamCircle(cx, cy, r)
        points = circle.draw_circle()
        x_coords = [point[0] for point in points]
        y_coords = [point[1] for point in points]
        ax4.scatter(x_coords, y_coords, c=[colors[i]], s=15, marker='s', label=f'r={r}')
        ax4.scatter(cx, cy, c='black', s=50, marker='x', linewidths=2)
    ax4.set_aspect('equal')
    ax4.grid(True, alpha=0.3)
    ax4.set_title('Contoh 4: Lingkaran Konsentris', fontweight='bold')
    ax4.set_xlabel('X')
    ax4.set_ylabel('Y')
    ax4.legend(fontsize=8)
    
    print("Contoh 5: Menggambar lingkaran di berbagai posisi")
    print("-" * 60)
    circles_scattered = [
        (30, 30, 15),
        (70, 30, 12),
        (30, 70, 10),
        (70, 70, 18),
        (50, 50, 8),
    ]
    
    ax5 = plt.subplot(2, 3, 5)
    colors = plt.cm.viridis(np.linspace(0, 1, len(circles_scattered)))
    for i, (cx, cy, r) in enumerate(circles_scattered):
        circle = BresenhamCircle(cx, cy, r)
        points = circle.draw_circle()
        x_coords = [point[0] for point in points]
        y_coords = [point[1] for point in points]
        ax5.scatter(x_coords, y_coords, c=[colors[i]], s=15, marker='s', label=f'C{i+1}')
        ax5.scatter(cx, cy, c='black', s=50, marker='x', linewidths=2)
    ax5.set_aspect('equal')
    ax5.grid(True, alpha=0.3)
    ax5.set_title('Contoh 5: Lingkaran Berbagai Posisi', fontweight='bold')
    ax5.set_xlabel('X')
    ax5.set_ylabel('Y')
    ax5.legend(fontsize=8)
    
    ax6 = plt.subplot(2, 3, 6)
    ax6.axis('off')
    info_text = f"""
ALGORITMA BRESENHAM CIRCLE
{'=' * 30}

Statistik:
• Contoh 1: {stats1['total_points']} titik
• Contoh 2: {stats2['total_points']} titik  
• Contoh 3: {stats3['total_points']} titik

Keunggulan:
✓ Hanya integer arithmetic
✓ Efisien & cepat
✓ Simetri 8-octant
✓ Tidak perlu floating-point

Rumus Decision Parameter:
p₀ = 3 - 2r
• Jika p < 0: p = p + 4x + 6
• Jika p ≥ 0: p = p + 4(x-y) + 10

Dibuat: {stats1['center']}
    """
    ax6.text(0.1, 0.5, info_text, fontsize=10, family='monospace',
             verticalalignment='center', bbox=dict(boxstyle='round', 
             facecolor='wheat', alpha=0.5))
    
    plt.suptitle('Implementasi Algoritma Bresenham untuk Lingkaran', 
                 fontsize=16, fontweight='bold', y=0.98)
    plt.tight_layout()
    plt.show()
    
    print()
    print("=" * 60)
    print("DEMONSTRASI SELESAI - Semua lingkaran ditampilkan dalam satu window")
    print("=" * 60)


if __name__ == "__main__":
    main()
