import matplotlib.pyplot as plt

def draw_data(circle1, circle2):
    fig, ax = plt.subplots()

    c1 = plt.Circle((circle1["x"], circle1["y"]), circle1["r"], fill=False, color="blue")
    ax.add_patch(c1)

    c2 = plt.Circle((circle2["x"], circle2["y"]), circle2["r"], fill=False, color="red")
    ax.add_patch(c2)

    ax.set_aspect("equal")

    min_x = min(circle1["x"] - circle1["r"], circle2["x"] - circle2["r"])
    max_x = max(circle1["x"] + circle1["r"], circle2["x"] + circle2["r"])
    min_y = min(circle1["y"] - circle1["r"], circle2["y"] - circle2["r"])
    max_y = max(circle1["y"] + circle1["r"], circle2["y"] + circle2["r"])

    ax.set_xlim(min_x - 1, max_x + 1)
    ax.set_ylim(min_y - 1, max_y + 1)

    plt.show()
