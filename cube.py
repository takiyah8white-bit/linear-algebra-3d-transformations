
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

# Create the 3D graph
fig = plt.figure(figsize=(8, 7))
ax = fig.add_subplot(111, projection="3d")

# Draw the original cube in blue
for start, end in edges:
    points = vertices[[start, end]]

    ax.plot(
        points[:, 0],
        points[:, 1],
        points[:, 2],
        color="blue",
        linewidth=2
    )

# Set axis limits
ax.set_xlim(0, 1)
ax.set_ylim(0, 1)
ax.set_zlim(0, 1)

# Label the graph
ax.set_title("Original 3D Cube")
ax.set_xlabel("X")
ax.set_ylabel("Y")
ax.set_zlabel("Z")

# Keep the cube proportions equal
ax.set_box_aspect((1, 1, 1))

# Add a legend
ax.plot([], [], [], color="blue", label="Original Cube")
ax.legend()

plt.show()

