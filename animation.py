
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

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

# Size of the 3D space
boundary = 5

# Starting position and balanced movement speed
position = np.array([1.0, 1.0, 1.0])
velocity = np.array([0.045, 0.035, 0.055])

# Create the 3D graph
fig = plt.figure(figsize=(8, 7))
ax = fig.add_subplot(111, projection="3d")

ax.set_xlim(0, boundary)
ax.set_ylim(0, boundary)
ax.set_zlim(0, boundary)

ax.set_xlabel("X")
ax.set_ylabel("Y")
ax.set_zlabel("Z")
ax.set_title("3D Bouncing Cube Animation")

ax.set_box_aspect((1, 1, 1))

# Create the cube's lines
cube_lines = []

for start, end in edges:
    line, = ax.plot(
        [], [], [],
        color="blue",
        linewidth=2
    )
    cube_lines.append(line)

# Store the cube's movement trail
trail = []
trail_line, = ax.plot(
    [], [], [],
    color="red",
    linestyle="--",
    linewidth=1.5,
    label="Movement Trail"
)

ax.plot([], [], [], color="blue", label="Moving Cube")
ax.legend()

# Update the cube for each animation frame
def update(frame):
    global position, velocity

    # Move the cube
    position += velocity

    # Bounce off each boundary
    for i in range(3):
        if position[i] <= 0:
            position[i] = 0
            velocity[i] *= -1

        elif position[i] >= boundary - 1:
            position[i] = boundary - 1
            velocity[i] *= -1

    # Apply translation to all 8 vertices
    moved_vertices = vertices + position

    # Update all 12 cube edges
    for line, (start, end) in zip(cube_lines, edges):
        points = moved_vertices[[start, end]]

        line.set_data(
            points[:, 0],
            points[:, 1]
        )
        line.set_3d_properties(points[:, 2])

    # Track the cube's center
    center = position + 0.5
    trail.append(center.copy())

    # Keep only the most recent 60 positions
    if len(trail) > 60:
        trail.pop(0)

    trail_points = np.array(trail)

    trail_line.set_data(
        trail_points[:, 0],
        trail_points[:, 1]
    )
    trail_line.set_3d_properties(
        trail_points[:, 2]
    )

    return cube_lines + [trail_line]

# Create and run the animation
ani = FuncAnimation(
    fig,
    update,
    frames=None,
    interval=40,
    blit=False,
    repeat=True,
    cache_frame_data=False
)

plt.show()
