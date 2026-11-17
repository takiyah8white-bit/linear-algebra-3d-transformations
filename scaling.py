
import numpy as np
import matplotlib.pyplot as plt

#the original cube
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

#the cube's edges
edges = [
    (0, 1), (1, 2), (2, 3), (3, 0),
    (4, 5), (5, 6), (6, 7), (7, 4),
    (0, 4), (1, 5), (2, 6), (3, 7)
]

#creating a scaling matrix
scaling_matrix = np.array([
    [2, 0, 0],
    [0, 2, 0],
    [0, 0, 2]
])

#applying the scaling transformation
scaled_vertices = vertices @ scaling_matrix.T

#creating a 3D graph
fig = plt.figure()
ax = fig.add_subplot(111, projection="3d")

#drawing both cubes
for start, end in edges:

    # Original cube (blue)
    original = vertices[[start, end]]
    ax.plot(
        original[:, 0],
        original[:, 1],
        original[:, 2],
        color="blue"
    )

    # Scaled cube (red)
    scaled = scaled_vertices[[start, end]]
    ax.plot(
        scaled[:, 0],
        scaled[:, 1],
        scaled[:, 2],
        color="red"
    )

#labeling the graph
ax.set_title("3D Scaling Transformation")
ax.set_xlabel("X")
ax.set_ylabel("Y")
ax.set_zlabel("Z")

ax.set_xlim(0, 2)
ax.set_ylim(0, 2)
ax.set_zlim(0, 2)
ax.set_box_aspect((1, 1, 1))

plt.show()

#the original is in blue and the scaled is in red
#the scaling factor is 2 in all dimensions