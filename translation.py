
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

# Translation matrix using homogeneous coordinates
# Move 2 units along X, 1 along Y, and 1 along Z
translation_matrix = np.array([
    [1, 0, 0, 2],
    [0, 1, 0, 1],
    [0, 0, 1, 1],
    [0, 0, 0, 1]
])

# Add a fourth coordinate (1) to each vertex
ones = np.ones((vertices.shape[0], 1))
homogeneous_vertices = np.hstack((vertices, ones))

# Apply the translation transformation
translated_homogeneous = homogeneous_vertices @ translation_matrix.T

# Convert back to 3D coordinates
translated_vertices = translated_homogeneous[:, :3]

# Display our reference vertex before and after translation
print("Original Vertex:", vertices[6])
print("Translated Vertex:", translated_vertices[6])

# Create the 3D graph
fig = plt.figure(figsize=(8, 7))
ax = fig.add_subplot(111, projection="3d")

# Draw the original and translated cubes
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

    # Translated cube (red)
    translated = translated_vertices[[start, end]]
    ax.plot(
        translated[:, 0],
        translated[:, 1],
        translated[:, 2],
        color="red",
        linewidth=2
    )

# Set axis limits
ax.set_xlim(-0.5, 3.5)
ax.set_ylim(-0.5, 2.5)
ax.set_zlim(-0.5, 2.5)

# Label the graph
ax.set_title("3D Translation Transformation")
ax.set_xlabel("X")
ax.set_ylabel("Y")
ax.set_zlabel("Z")

# Keep axis proportions consistent with their ranges
ax.set_box_aspect((4, 3, 3))

# Add a legend
ax.plot([], [], [], color="blue", label="Original Cube")
ax.plot([], [], [], color="red", label="Translated Cube")
ax.legend()

plt.show()

