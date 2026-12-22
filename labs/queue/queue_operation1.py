class Queue:
    def __init__(self, capacity):
        self.capacity = capacity
        self.queue = [None] * capacity
        self.front = -1
        self.rear = -1
        
    def is_full(self):
        return self.rear == self.capacity - 1

    def is_empty(self):
        return self.front == -1

    def enqueue(self, item):
        if self.is_full():
            print("Overflow")
            return
        if self.is_empty():
            self.front = 0
        self.rear += 1
        self.queue[self.rear] = item
        print(f"Enqueued: {item}")

    def dequeue(self):
        if self.is_empty():
            print("Underflow")
            return None
        item = self.queue[self.front]
        if self.front == self.rear:
            self.front = -1
            self.rear = -1
        else:
            self.front += 1
        return item

# creating queue and implementing the operations
q = Queue(3)
q.enqueue(10)
q.enqueue(20)
q.enqueue(30)
q.enqueue(40) 
print("Enqueued:", q.enqueue(50))
