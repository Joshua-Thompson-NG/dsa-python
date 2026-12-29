# Singly Linked List
from librt.vecs import append


class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None

    def prepend(self, data):
        """Insert at the beginning: O(1)"""
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    def append(self, data):
        """Insert at the end: O(n)"""
        new_node = Node(data)
        if not self.head :
            self.head = new_node
            return

        curr = self.head
        while curr.next:
            curr = curr.next
        curr.next = new_node

    def delete(self, data):
        """Delete: O(n)"""
        curr = self.head

        if curr and curr.data == data:
            self.head = curr.next
            return

        prev = None
        while curr and curr.data != data:
            prev = curr
            curr = curr.next
        if not curr:
            return
        prev.next = curr.next


    def display(self):
        """Display: O(n)"""
        elements = []
        curr = self.head
        while curr:
            elements.append(str(curr.data))
            curr = curr.next
        print(" -> ".join(elements) + " -> None")

ll = LinkedList()
ll.append(10)
ll.append(20)
ll.prepend(5)
ll.append(10)
ll.display()

ll.delete(10)
ll.display()

