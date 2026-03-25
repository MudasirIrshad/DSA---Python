# A node in a singly linked list contains two parts: the data and a reference to the next node in the list. The data can be of any type, and the next reference is used to link the nodes together to form the list. The last node in the list will have its next reference set to None, indicating the end of the list.
class Node:
    
    def __init__(self, data, next = None):
        self.data = data
        self.next = next

# A singly linked list is a data structure that consists of a sequence of nodes, where each node contains data and a reference to the next node in the sequence. The first node is called the head, and the last node is called the tail. The linked list allows for efficient insertion and deletion of elements, as well as dynamic resizing. It is commonly used in situations where the size of the list is not known in advance or when frequent insertions and deletions are required.
class SinglyLL:
    def __init__(self, head = None) :
        self.head = head
    

    # Insert at end of the linked list we first create a new node with the given data and then we check if the head is None or not if it is None then we make the head point to the new node otherwise we traverse the linked list until we reach the last node and then we make the next of the last node point to the new node.
    def insertAtEnd(self, data):
        temp = Node(data)
        if self.head is None:
            self.head = temp
            return
        else:
            t1 = self.head
            while t1.next is not None:
                t1 = t1.next
            t1.next = temp

# Insert at the beginning of the linked list we first create a new node with the given data and then we make the next of the new node point to the head and then we make the head point to the new node.
    def insertAtBeginning(self, data):
        temp = Node(data)
        temp.next = self.head
        self.head = temp    


    # Insert at a specific position in the linked list we first create a new node with the given data and then we check if the head is None or not if it is None then we make the head point to the new node otherwise we traverse the linked list until we find the node with the value to insert after and then we make the next of the new node point to the next of the node with the value to insert after and then we make the next of the node with the value to insert after point to the new node.
    def insertAtPosition(self, data, value_to_insert_after):
        temp = Node(data)

        if self.head is None:
            self.head = temp
            return
        else:
            t1 = self.head
            
            while t1 is not None:
                if t1.data == value_to_insert_after:
                    temp.next = t1.next
                    t1.next = temp
                    return
                if t1.next is None:
                    t1.next = temp
                    return
                t1 = t1.next

    # Delete a node at a specific position in the linked list we first check if the head is None or not if it is None then we return otherwise we traverse the linked list until we find the node with the value to delete and then we make the next of the previous node point to the next of the node with the value to delete and then we return.
    def deleteAtPosition(self, value_to_delete):
        t1 = self.head
        prev = t1

        if t1 is not None and t1.data == value_to_delete:
            self.head = t1.next
            return

        while t1 is not None:
            if t1.data == value_to_delete:
                prev.next = t1.next
                return
            prev = t1
            t1 = t1.next


    # To print the linked list we start from the head and we keep on printing the data of the current node and then we move to the next node until we reach the end of the linked list.
    def printLL(self):
        temp = self.head
        
        while temp is not None:
            print(temp.data, end = " ")
            temp = temp.next
        print()




obj = SinglyLL()
obj.insertAtEnd(10)
obj.insertAtEnd(20)
obj.insertAtEnd(30)
obj.insertAtBeginning(98)
obj.insertAtPosition(100, 30)
obj.deleteAtPosition(30)


obj.printLL()