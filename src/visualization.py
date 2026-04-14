import matplotlib
matplotlib.use('TkAgg')

import matplotlib.pyplot as plt

def interactive_grid(grid, start, goal, path=None):
    fig, ax = plt.subplots()

    def draw():
        ax.clear()
        ax.imshow(grid, cmap='gray')

        # Draw path if exists
        if path:
            x = [p[1] for p in path]
            y = [p[0] for p in path]
            ax.plot(x, y, color='blue', linewidth=2)

        # Draw start and goal
        ax.scatter(start[1], start[0], c='green', s=100)
        ax.scatter(goal[1], goal[0], c='red', s=100)

        ax.set_title("Click to add/remove obstacles | Press ENTER to run")
        plt.draw()

    def onclick(event):
        if event.xdata is not None and event.ydata is not None:
            x = int(event.ydata)
            y = int(event.xdata)

            if (x, y) != start and (x, y) != goal:
                grid[x][y] = 1 if grid[x][y] == 0 else 0
                draw()

    def onkey(event):
        if event.key == 'enter':
            plt.close()

    fig.canvas.mpl_connect('button_press_event', onclick)
    fig.canvas.mpl_connect('key_press_event', onkey)

    draw()
    plt.show()

    return grid