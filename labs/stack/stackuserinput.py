
class Stack:
    def __init__(self):
        self.stack = []

    # Insert an element
    def push(self, element):
        self.stack.append(element)

    # Remove the top element
    def pop(self):
        if self.isEmpty():
            return "Stack is empty"
        return self.stack.pop()

    # View the top element
    def peek(self):
        if self.isEmpty():
            return "Stack is empty"
        return self.stack[-1]

    # Check if stack is empty
    def isEmpty(self):
        return len(self.stack) == 0

    # Return stack size
    def size(self):
        return len(self.stack)


# Create a stack
myStack = Stack()

# Menu-driven program
while True:
    print("\n--- STACK OPERATIONS ---")
    print("1. Push")
    print("2. Pop")
    print("3. Peek")
    print("4. Check if Empty")
    print("5. Size")
    print("6. Display Stack")
    print("7. Exit")

    choice = input("Enter your choice: ")

    if choice == '1':
        element = input("Enter element to push: ")
        myStack.push(element)
        print(element, "inserted successfully!")

    elif choice == '2':
        print("Popped:", myStack.pop())

    elif choice == '3':
        print("Top element:", myStack.peek())

    elif choice == '4':
        print("Is Empty:", myStack.isEmpty())

    elif choice == '5':
        print("Stack Size:", myStack.size())

    elif choice == '6':
        print("Stack:", myStack.stack)

    elif choice == '7':
        print("Program terminated.")
        break

    else:
        print("Invalid choice! Try again.")
