import map_mode
import grid_mode


def main():

    while True:

        print("\n==============================")
        print("PATHFINDING VISUALIZER")
        print("==============================")
        print("1 → Map Mode")
        print("2 → Grid Mode")
        print("0 → Exit")
        print("==============================\n")

        choice = input("Select mode (1 / 2 / 0): ")

        if choice == "1":
            print("\nLaunching Map Mode...\n")
            map_mode.main()

        elif choice == "2":
            print("\nLaunching Grid Mode...\n")
            grid_mode.main()

        elif choice == "0":
            print("Exiting program...")
            break

        else:
            print("Invalid choice. Try again.")


# ✅ CRITICAL LINE
if __name__ == "__main__":
    main()
