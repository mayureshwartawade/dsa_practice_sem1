class Node:
    def __init__(self, data):
        self.data, self.next = data, None

class LinkedList:
    def __init__(self):
        self.head = None

    def insert_begin(self, data):
        node = Node(data)
        node.next = self.head
        self.head = node

    def insert_end(self, data):
        node = Node(data)
        if not self.head:
            self.head = node
            return
        temp = self.head
        while temp.next:
            temp = temp.next
        temp.next = node

    def search(self, key):
        temp = self.head
        while temp:
            if temp.data == key:
                return True
            temp = temp.next
        return False

    def delete(self, key):
        if not self.head:
            return False
        if self.head.data == key:
            self.head = self.head.next
            return True
        temp = self.head
        while temp.next:
            if temp.next.data == key:
                temp.next = temp.next.next
                return True
            temp = temp.next
        return False

    def display(self):
        temp, values = self.head, []
        while temp:
            values.append(str(temp.data))
            temp = temp.next
        print(" -> ".join(values) + (" -> None" if values else "List is empty"))

if __name__ == "__main__":
    ll = LinkedList()
    for x in [10, 20, 30, 40, 50]:
        ll.insert_end(x)
    ll.insert_begin(5)
    ll.insert_end(60)
    ll.display()
    print("Search 30:", ll.search(30))
    print("Delete 20:", ll.delete(20))
    ll.display()
