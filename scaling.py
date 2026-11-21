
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

# Scaling matrix (multiply each coordinate by 2)
scaling_matrix = np.array([
    [2, 0, 0],
    [0, 2, 0],
    [0, 0, 2]
])

# Apply the scaling transformation
scaled_vertices = vertices @ scaling_matrix.T

# Display our reference vertex before and after scaling
print("Original Vertex:", vertices[6])
print("Scaled Vertex:", scaled_vertices[6])

# Create the 3D graph
fig = plt.figure(figsize=(8, 7))
ax = fig.add_subplot(111, projection="3d")

# Draw the original and scaled cubes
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

    # Scaled cube (red)
    scaled = scaled_vertices[[start, end]]
    ax.plot(
        scaled[:, 0],
        scaled[:, 1],
        scaled[:, 2],
        color="red",
        linewidth=2
    )

# Set axis limits
ax.set_xlim(0, 2)
ax.set_ylim(0, 2)
ax.set_zlim(0, 2)

# Label the graph
ax.set_title("3D Scaling Transformation")
ax.set_xlabel("X")
ax.set_ylabel("Y")
ax.set_zlabel("Z")

# Keep equal proportions
ax.set_box_aspect((1, 1, 1))

# Add a legend
ax.plot([], [], [], color="blue", label="Original Cube")
ax.plot([], [], [], color="red", label="Scaled Cube")
ax.legend()

plt.show()
