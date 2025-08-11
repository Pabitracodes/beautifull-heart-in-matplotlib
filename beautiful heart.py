import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import LinearSegmentedColormap

# Create figure with superior quality
plt.figure(figsize=(12, 10), dpi=100)
plt.gca().set_facecolor('black')

# Enhanced parametric equations for perfect heart
def perfect_heart(t, scale=1, offset_x=0, offset_y=0):
    x = scale * 16 * np.sin(t)**3 + offset_x
    y = scale * (13 * np.cos(t) - 5 * np.cos(2*t) - 2 * np.cos(3*t) - np.cos(4*t)) + offset_y
    return x, y

# High-resolution parameter
t = np.linspace(0, 2*np.pi, 2000)

# Custom gradient colormap from deep red to bright magenta
colors_list = ['#000000', '#4B0000', '#8B0000', '#DC143C', '#FF1493', '#FF69B4', '#FF00FF', '#FFFFFF']
n_bins = 256
custom_cmap = LinearSegmentedColormap.from_list('heart_gradient', colors_list, N=n_bins)

# Create 15 layers for ultimate infinite effect
n_layers = 15
for i in range(n_layers):
    scale = 1.2 - (i * 0.08)
    alpha = 0.9 - (i * 0.05)
    
    # Get color from custom gradient
    color_intensity = i / (n_layers - 1)
    color = custom_cmap(color_intensity)
    
    # Calculate heart coordinates
    x, y = perfect_heart(t, scale)
    
    # Plot with varying line widths
    line_width = 4 - (i * 0.2)
    if line_width < 0.5:
        line_width = 0.5
        
    plt.plot(x, y, color=color, linewidth=line_width, alpha=alpha, zorder=n_layers-i)

# Add glowing effect with multiple outer rings
glow_scales = [1.3, 1.35, 1.4]
glow_colors = ['#FF1493', '#FF69B4', '#FFCCCB']
glow_alphas = [0.3, 0.2, 0.1]

for scale, color, alpha in zip(glow_scales, glow_colors, glow_alphas):
    x, y = perfect_heart(t, scale)
    plt.plot(x, y, color=color, linewidth=1, alpha=alpha, zorder=0)

# Enhanced sparkle constellation
np.random.seed(42)
for i in range(200):
    # Create sparkles in heart-shaped region
    angle = np.random.uniform(0, 2*np.pi)
    radius = np.random.uniform(5, 25)
    sparkle_x = radius * np.cos(angle) + np.random.uniform(-10, 10)
    sparkle_y = radius * np.sin(angle) + np.random.uniform(-8, 12)
    
    # Varying sparkle sizes and colors
    size = np.random.uniform(0.5, 15)
    brightness = np.random.uniform(0.3, 1.0)
    
    if i % 3 == 0:
        color = 'white'
    elif i % 3 == 1:
        color = '#FFB6C1'
    else:
        color = '#FF69B4'
    
    plt.scatter(sparkle_x, sparkle_y, c=color, s=size, alpha=brightness, zorder=20)

# Add central brilliant point
plt.scatter(0, 0, c='white', s=50, alpha=1.0, zorder=25, edgecolors='#FF1493', linewidth=1)

# Perfect axis settings
plt.axis('equal')
plt.axis('off')
plt.title('❤️ INFINITE HEART - PERFECTION ❤️', fontsize=24, color='#FF69B4', 
          fontweight='bold', pad=20)

# Optimal viewing window
plt.xlim(-30, 30)
plt.ylim(-25, 25)

# Remove all margins for pure art
plt.subplots_adjust(left=0, right=1, top=0.95, bottom=0.05)

# Display the masterpiece
plt.show()

print("🌟 ULTIMATE PERFECTION ACHIEVED! 🌟")
print("💖 The most beautiful heart ever created in matplotlib! 💖")
