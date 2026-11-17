
import numpy as np
import matplotlib.pyplot as plt


point = np.array([2, 3, 4])


scale_matrix = np.array([
    [2, 0, 0],
    [0, 2, 0],
    [0, 0, 2]
])


new_point = scale_matrix @ point

print("Original Point:", point)
print("Transformed Point:", new_point)


fig = plt.figure()
ax = fig.add_subplot(111, projection="3d")

ax.scatter(*point, color="blue", label="Original")
ax.scatter(*new_point, color="red", label="Transformed")

ax.set_xlabel("X")
ax.set_ylabel("Y")
ax.set_zlabel("Z")
ax.legend()

plt.show()
