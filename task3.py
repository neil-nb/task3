# # # # make me a code using pytorch that creates a triflake and calculates its dimension
# # # # 

# # # import torch
# # # import matplotlib.pyplot as plt
# # # import math

# # # def generate_triflake(order, p1, p2, p3):
# # #     """
# # #     Recursively generate points for the Triflake (Koch snowflake on triangle).
    
# # #     Args:
# # #         order (int): Recursion depth.
# # #         p1, p2, p3 (Tensor): Vertices of the triangle.

# # #     Returns:
# # #         List[Tensor]: List of points approximating the Triflake.
# # #     """
# # #     def koch_curve(a, b, order):
# # #         if order == 0:
# # #             return [a, b]
# # #         one_third = a + (b - a) / 3
# # #         two_third = a + 2 * (b - a) / 3
# # #         direction = b - a
# # #         perp = torch.tensor([[0., -1.], [1., 0.]]) @ direction / 3.0
# # #         peak = one_third + perp / torch.norm(perp) * torch.norm(direction) / (2 * math.sqrt(3))
        
# # #         return (koch_curve(a, one_third, order - 1) +
# # #                 koch_curve(one_third, peak, order - 1)[1:] +
# # #                 koch_curve(peak, two_third, order - 1)[1:] +
# # #                 koch_curve(two_third, b, order - 1)[1:])

# # #     # Get full triangle curve
# # #     a = koch_curve(p1, p2, order)
# # #     b = koch_curve(p2, p3, order)[1:]
# # #     c = koch_curve(p3, p1, order)[1:]
# # #     return torch.stack(a + b + c)

# # # def calculate_triflake_dimension():
# # #     """
# # #     Fractal dimension of the Koch-style Triflake:
    
# # #     - Each segment replaced with 4 segments (N = 4)
# # #     - Each scaled by 1/3 (S = 3)
# # #     So:
# # #         D = log(4) / log(3)
# # #     """
# # #     return math.log(4) / math.log(3)

# # # def plot_triflake(points):
# # #     """Plot the Triflake fractal using matplotlib."""
# # #     x, y = points[:, 0], points[:, 1]
# # #     plt.figure(figsize=(7, 7))
# # #     plt.plot(x.tolist() + [x[0].item()], y.tolist() + [y[0].item()], color='purple', linewidth=0.8)
# # #     plt.title("Triflake (Koch Snowflake)")
# # #     plt.axis('equal')
# # #     plt.axis('off')
# # #     plt.show()

# # # # ==== Usage ====

# # # # Define initial equilateral triangle
# # # side_length = 1.0
# # # p1 = torch.tensor([0.0, 0.0])
# # # p2 = torch.tensor([1.0, 0.0])
# # # height = math.sqrt(3) / 2
# # # p3 = torch.tensor([0.5, height])

# # # order = 4  # Try 3–5 for balance of detail and speed
# # # points = generate_triflake(order, p1, p2, p3)
# # # dimension = calculate_triflake_dimension()

# # # print(f"Triflake fractal dimension (theoretical): {dimension:.5f}")
# # # print(f"Generated {points.shape[0]} points at order {order}")
# # # plot_triflake(points)


# # # Animate this fractal
# # # 

# # import torch
# # import matplotlib.pyplot as plt
# # import matplotlib.animation as animation
# # import math

# # # --- Fractal Generation Functions ---

# # def koch_curve(a, b, order):
# #     if order == 0:
# #         return [a, b]
# #     one_third = a + (b - a) / 3
# #     two_third = a + 2 * (b - a) / 3
# #     direction = b - a
# #     perp = torch.tensor([[0., -1.], [1., 0.]]) @ direction / 3.0
# #     peak = one_third + perp / torch.norm(perp) * torch.norm(direction) / (2 * math.sqrt(3))

# #     return (koch_curve(a, one_third, order - 1) +
# #             koch_curve(one_third, peak, order - 1)[1:] +
# #             koch_curve(peak, two_third, order - 1)[1:] +
# #             koch_curve(two_third, b, order - 1)[1:])

# # def generate_triflake(order, p1, p2, p3):
# #     a = koch_curve(p1, p2, order)
# #     b = koch_curve(p2, p3, order)[1:]
# #     c = koch_curve(p3, p1, order)[1:]
# #     return torch.stack(a + b + c)

# # # --- Setup Triangle ---
# # side_length = 1.0
# # p1 = torch.tensor([0.0, 0.0])
# # p2 = torch.tensor([1.0, 0.0])
# # height = math.sqrt(3) / 2
# # p3 = torch.tensor([0.5, height])

# # # --- Animation Parameters ---
# # max_order = 5
# # fig, ax = plt.subplots(figsize=(6, 6))
# # line, = ax.plot([], [], color='blue', lw=1)

# # def init():
# #     ax.set_xlim(-0.1, 1.1)
# #     ax.set_ylim(-0.1, height + 0.1)
# #     ax.set_aspect('equal')
# #     ax.axis('off')
# #     return line,

# # def update(frame):
# #     order = frame
# #     points = generate_triflake(order, p1, p2, p3)
# #     x, y = points[:, 0], points[:, 1]
# #     # Connect to start
# #     x = torch.cat([x, x[:1]])
# #     y = torch.cat([y, y[:1]])
# #     line.set_data(x.numpy(), y.numpy())
# #     ax.set_title(f"Triflake Fractal (Order {order})", fontsize=12)
# #     return line,

# # ani = animation.FuncAnimation(
# #     fig, update, frames=range(0, max_order + 1),
# #     init_func=init, blit=True, repeat=False, interval=1000
# # )

# # plt.show()


# # show that this fractal is self-repeating

# import torch
# import matplotlib.pyplot as plt
# import math

# # --- Koch Curve & Triflake ---

# def koch_curve(a, b, order):
#     if order == 0:
#         return [a, b]
#     one_third = a + (b - a) / 3
#     two_third = a + 2 * (b - a) / 3
#     direction = b - a
#     perp = torch.tensor([[0., -1.], [1., 0.]]) @ direction / 3.0
#     peak = one_third + perp / torch.norm(perp) * torch.norm(direction) / (2 * math.sqrt(3))

#     return (koch_curve(a, one_third, order - 1) +
#             koch_curve(one_third, peak, order - 1)[1:] +
#             koch_curve(peak, two_third, order - 1)[1:] +
#             koch_curve(two_third, b, order - 1)[1:])

# def generate_triflake(order, p1, p2, p3):
#     a = koch_curve(p1, p2, order)
#     b = koch_curve(p2, p3, order)[1:]
#     c = koch_curve(p3, p1, order)[1:]
#     return torch.stack(a + b + c)

# # --- Main Triangle Vertices ---
# side_length = 1.0
# p1 = torch.tensor([0.0, 0.0])
# p2 = torch.tensor([1.0, 0.0])
# height = math.sqrt(3) / 2
# p3 = torch.tensor([0.5, height])

# # --- Parameters ---
# order = 3  # Reasonable depth
# points = generate_triflake(order, p1, p2, p3)

# # --- Zoom in on a Corner (Self-similarity demo) ---

# # Select a bounding box to zoom into (lower-left corner triangle)
# zoom_box = {
#     "xmin": 0.0,
#     "xmax": 1/3,
#     "ymin": 0.0,
#     "ymax": (1/3) * math.sqrt(3) / 2
# }

# # Filter points in that region
# mask = (
#     (points[:, 0] >= zoom_box["xmin"]) & (points[:, 0] <= zoom_box["xmax"]) &
#     (points[:, 1] >= zoom_box["ymin"]) & (points[:, 1] <= zoom_box["ymax"])
# )
# zoomed_points = points[mask]

# # Scale zoomed points to match full view (show similarity)
# scale = 3.0  # because it's 1/3 of original
# zoomed_scaled = (zoomed_points - torch.tensor([0.0, 0.0])) * scale

# # --- Plot ---
# fig, ax = plt.subplots(figsize=(8, 8))
# ax.set_aspect('equal')
# ax.axis('off')

# # Full triflake
# ax.plot(torch.cat([points[:, 0], points[:1, 0]]),
#         torch.cat([points[:, 1], points[:1, 1]]),
#         color='blue', linewidth=1, label='Full Triflake')

# # Zoomed region (overlayed, in red)
# ax.plot(torch.cat([zoomed_scaled[:, 0], zoomed_scaled[:1, 0]]),
#         torch.cat([zoomed_scaled[:, 1], zoomed_scaled[:1, 1]]),
#         color='red', linewidth=1.5, linestyle='--', label='Zoomed Self-Similar Region')

# ax.legend(loc='upper right')
# ax.set_title("Triflake: Visualizing Self-Similarity")
# plt.show()

# Vectorise these operations
import torch
import matplotlib.pyplot as plt
import math

device = 'cuda' if torch.cuda.is_available() else 'cpu'

def initialize_base_triangle():
    """Returns a base equilateral triangle in 2D space."""
    p1 = torch.tensor([0.0, 0.0], device=device)
    p2 = torch.tensor([1.0, 0.0], device=device)
    height = math.sqrt(3) / 2
    p3 = torch.tensor([0.5, height], device=device)
    return torch.stack([p1, p2, p3], dim=0).unsqueeze(0)  # (1, 3, 2)

def get_koch_triangles(triangles):
    """
    Given a batch of triangles (N, 3, 2), return new triangles formed by applying
    the Koch transformation to each side.
    """
    A = triangles[:, 0]
    B = triangles[:, 1]
    C = triangles[:, 2]

    # Helper to create peaks and segments on each side
    def create_side_triangles(P1, P2):
        v = P2 - P1
        one_third = P1 + v / 3
        two_third = P1 + 2 * v / 3

        # Perpendicular vector for peak
        perp = torch.stack([-v[:, 1], v[:, 0]], dim=-1)
        norm = torch.norm(perp, dim=-1, keepdim=True)
        peak = (P1 + P2) / 2 + (perp / norm) * (torch.norm(v, dim=-1, keepdim=True) / (2 * math.sqrt(3)))

        triangle = torch.stack([one_third, peak, two_third], dim=1)
        return triangle

    # Generate Koch triangles on each side
    t1 = create_side_triangles(A, B)
    t2 = create_side_triangles(B, C)
    t3 = create_side_triangles(C, A)

    # Stack all new triangles
    return torch.cat([t1, t2, t3], dim=0)

def generate_triflake(order):
    triangles = initialize_base_triangle()  # shape (1, 3, 2)
    for _ in range(order):
        triangles = get_koch_triangles(triangles)
    return triangles

def plot_triflake(triangles):
    """Plots all triangles from the batch."""
    plt.figure(figsize=(8, 8))
    for tri in triangles:
        x = torch.cat([tri[:, 0], tri[0:1, 0]]).cpu()
        y = torch.cat([tri[:, 1], tri[0:1, 1]]).cpu()
        plt.plot(x, y, color='darkviolet', linewidth=0.6)
    plt.axis('equal')
    plt.axis('off')
    plt.title("Vectorized Triflake Fractal")
    plt.show()

# ==== Run It ====
order = 4  # Try 3 to 6 depending on speed
triangles = generate_triflake(order)
print(f"Generated {triangles.shape[0]} triangles at order {order}")
plot_triflake(triangles)
