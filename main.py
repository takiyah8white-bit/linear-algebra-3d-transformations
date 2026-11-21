
import numpy as np
import matplotlib.pyplot as plt

# Original point in 3D space
point = np.array([1, 1, 1])

# Scaling matrix (multiply each coordinate by 2)
scale_matrix = np.array([
    [2, 0, 0],
    [0, 2, 0],
    [0, 0, 2]
])

#the scaling transformation
new_point = scale_matrix @ point

#the coordinates
print("Original Point:", point)
print("Transformed Point:", new_point)

#the 3D graph
fig = plt.figure(figsize=(8, 7))
ax = fig.add_subplot(111, projection="3d")

# Plot the original and transformed points
ax.scatter(*point, color="blue", s=80, label="Original Point")
ax.scatter(*new_point, color="red", s=80, label="Transformed Point")

#consistent axis limits
ax.set_xlim(0, 3)
ax.set_ylim(0, 3)
ax.set_zlim(0, 3)

# Labels the axes and graph
ax.set_xlabel("X")
ax.set_ylabel("Y")
ax.set_zlabel("Z")
ax.set_title("3D Point Scaling Transformation")

ax.set_box_aspect((1, 1, 1))
ax.legend()

plt.show()
