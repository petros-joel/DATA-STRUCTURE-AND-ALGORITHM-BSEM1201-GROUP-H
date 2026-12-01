class Stack:
    def __init__(self):
        self.items = []

    # Add an item to the top of the stack
    def push(self, item):
        self.items.append(item)
        print(f"{item} added to the stack.")

    # Remove the top item
    def pop(self):
        if self.is_empty():
            print("Stack is empty. Nothing to remove.")
        else:
            removed = self.items.pop()
            print(f"{removed} removed from the stack.")

    # View the top item without removing it
    def peek(self):
        if self.is_empty():
            print("Stack is empty.")
        else:
            print(f"Top item: {self.items[-1]}")

    # Display all items
    def display(self):
        if self.is_empty():
            print("Stack is empty.")
        else:
            print("Stack (top to bottom):")
            for item in reversed(self.items):
                print(item)

    # Check whether the stack is empty
    def is_empty(self):
        return len(self.items) == 0


def main():
    stack = Stack()

    while True:
        print("\n===== STACK OPERATIONS =====")
        print("1. Push")
        print("2. Pop")
        print("3. Peek")
        print("4. Display")
        print("5. Check if Empty")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            item = input("Enter item to add: ")
            stack.push(item)

        elif choice == "2":
            stack.pop()

        elif choice == "3":
            stack.peek()

        elif choice == "4":
            stack.display()

        elif choice == "5":
            if stack.is_empty():
                print("The stack is empty.")
            else:
                print("The stack is not empty.")

        elif choice == "6":
            print("Exiting Stack program. Goodbye!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()