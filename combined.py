
import numpy as np
import matplotlib.pyplot as plt

# Original cube vertices (8 corners)
vertices = np.array([
    [0, 0, 0],
    [1, 0, 0],
    [1, 1, 0],
    [0, 1, 0],
    [0, 0, 1],
    [1, 0, 1],
    [1, 1, 1],
    [0, 1, 1]
])

# Cube edges (how the vertices connect)
edges = [
    (0, 1), (1, 2), (2, 3), (3, 0),
    (4, 5), (5, 6), (6, 7), (7, 4),
    (0, 4), (1, 5), (2, 6), (3, 7)
]

# Step 1: Scaling matrix (multiply by 2)
scaling_matrix = np.array([
    [2, 0, 0],
    [0, 2, 0],
    [0, 0, 2]
])

scaled_vertices = vertices @ scaling_matrix.T

# Step 2: Rotation matrix (90 degrees around Z-axis)
angle = np.radians(90)

rotation_matrix = np.array([
    [np.cos(angle), -np.sin(angle), 0],
    [np.sin(angle),  np.cos(angle), 0],
    [0,              0,             1]
])

rotated_vertices = scaled_vertices @ rotation_matrix.T
rotated_vertices = np.round(rotated_vertices, 10)

# Step 3: Translation using homogeneous coordinates
translation_matrix = np.array([
    [1, 0, 0, 2],
    [0, 1, 0, 1],
    [0, 0, 1, 1],
    [0, 0, 0, 1]
])

# Add a fourth coordinate to each rotated vertex
ones = np.ones((rotated_vertices.shape[0], 1))
homogeneous_vertices = np.hstack((rotated_vertices, ones))

# Apply translation
translated_homogeneous = homogeneous_vertices @ translation_matrix.T
combined_vertices = translated_homogeneous[:, :3]

# Display our reference vertex after each step
print("Original Vertex:", vertices[6])
print("After Scaling:", scaled_vertices[6])
print("After Rotation:", rotated_vertices[6])
print("After Translation:", combined_vertices[6])

# Create the 3D graph
fig = plt.figure(figsize=(8, 7))
ax = fig.add_subplot(111, projection="3d")

# Draw original cube (blue) and final cube (red)
for start, end in edges:

    original = vertices[[start, end]]
    ax.plot(
        original[:, 0],
        original[:, 1],
        original[:, 2],
        color="blue",
        linewidth=2
    )

    transformed = combined_vertices[[start, end]]
    ax.plot(
        transformed[:, 0],
        transformed[:, 1],
        transformed[:, 2],
        color="red",
        linewidth=2
    )

# Set axis limits
ax.set_xlim(-0.5, 3.5)
ax.set_ylim(-0.5, 3.5)
ax.set_zlim(-0.5, 3.5)

# Label the graph
ax.set_title("Combined 3D Transformations")
ax.set_xlabel("X")
ax.set_ylabel("Y")
ax.set_zlabel("Z")

# Keep equal proportions
ax.set_box_aspect((1, 1, 1))

# Add a legend
ax.plot([], [], [], color="blue", label="Original Cube")
ax.plot([], [], [], color="red", label="Transformed Cube")
ax.legend()

plt.show()
