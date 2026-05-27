class Node:
    
    def __init__(self, data):
        self.data = data
        self.next = None


class Linkedlist:

    def __init__(self):

        # Empty Linked List
        self.head = None

        # number of nodes
        self.n = 0


    def __len__(self):
        return self.n


    def insert_head(self, value):

        # create new node
        new_node = Node(value)

        # connection
        new_node.next = self.head

        # head update
        self.head = new_node

        # node count increase
        self.n = self.n + 1
        
L=Linkedlist()
L.insert_head(1)
L.insert_head(2)
L.insert_head(3)
L.insert_head(4)

print(len(L))

