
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

# Rotation matrix (90 degrees around the Z-axis)
angle = np.radians(90)

rotation_matrix = np.array([
    [np.cos(angle), -np.sin(angle), 0],
    [np.sin(angle),  np.cos(angle), 0],
    [0,              0,             1]
])

# Apply the rotation transformation
rotated_vertices = vertices @ rotation_matrix.T

# Round very small floating-point values to zero
rotated_vertices = np.round(rotated_vertices, 10)

# Display our reference vertex before and after rotation
print("Original Vertex:", vertices[6])
print("Rotated Vertex:", rotated_vertices[6])

# Create the 3D graph
fig = plt.figure(figsize=(8, 7))
ax = fig.add_subplot(111, projection="3d")

# Draw the original and rotated cubes
for start, end in edges:

    # Original cube (blue)
    original = vertices[[start, end]]
    ax.plot(
        original[:, 0],
        original[:, 1],
        original[:, 2],
        color="blue",
        linewidth=2
    )

    # Rotated cube (red)
    rotated = rotated_vertices[[start, end]]
    ax.plot(
        rotated[:, 0],
        rotated[:, 1],
        rotated[:, 2],
        color="red",
        linewidth=2
    )

# Set axis limits
ax.set_xlim(-1.5, 1.5)
ax.set_ylim(-1.5, 1.5)
ax.set_zlim(0, 1.5)

# Label the graph
ax.set_title("3D Rotation Transformation (90° Around Z-Axis)")
ax.set_xlabel("X")
ax.set_ylabel("Y")
ax.set_zlabel("Z")

# Keep axis proportions consistent with their ranges
ax.set_box_aspect((3, 3, 1.5))

# Add a legend
ax.plot([], [], [], color="blue", label="Original Cube")
ax.plot([], [], [], color="red", label="Rotated Cube")
ax.legend()

plt.show()
