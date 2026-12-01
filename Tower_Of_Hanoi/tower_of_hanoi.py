# Tower of Hanoi recursive algorithm used by the DCOMP320 project.

def tower_of_hanoi(n, source, auxiliary, destination):
    if n == 1:
        print(f"Move disk 1 from {source} to {destination}")
        return

    # Move n-1 disks from source to auxiliary
    tower_of_hanoi(n - 1, source, destination, auxiliary)

    # Move the largest disk to destination
    print(f"Move disk {n} from {source} to {destination}")

    # Move n-1 disks from auxiliary to destination
    tower_of_hanoi(n - 1, auxiliary, source, destination)


# Keep the original command-line version working when this file is run directly.
# The GUI can now import tower_of_hanoi() without being asked for terminal input.
if __name__ == "__main__":
    print("TOWER OF HANOI SOLVER")
    print("---------------------")

    try:
        disks = int(input("Enter the number of disks: "))

        if disks <= 0:
            print("Please enter a number greater than zero.")
        else:
            print(f"\nSteps to solve Tower of Hanoi with {disks} disks:\n")
            tower_of_hanoi(disks, "A", "B", "C")
            print(f"\nMinimum number of moves: {2 ** disks - 1}")

    except ValueError:
        print("Invalid input. Please enter a whole number.")
