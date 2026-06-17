from collections import deque

class Queue:
    def __init__(self):
        self.items = deque()  #assigning a deque to the queue variable

    def enqueue(self, item):
        self.items.append(item) #adding an item to the end of the queue

    def dequeue(self):
        return self.items.popleft() #removing and returning the item at the front of the queue

    def is_empty(self):
        return len(self.items) == 0 #checking if the queue is empty    