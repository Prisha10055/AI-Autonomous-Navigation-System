from environment import create_empty_grid
from path_planning import astar
from visualization import interactive_grid

def main():
    print("Starting program...")

    grid, start, goal = create_empty_grid()
    print("Grid created")

    # User places obstacles
    grid = interactive_grid(grid, start, goal)

    # Run path planning
    path = astar(grid, start, goal)

    if path:
        print("Path found!")
    else:
        print("No path found!")

    # Show final result
    interactive_grid(grid, start, goal, path)

if __name__ == "__main__":
    main()