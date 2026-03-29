# Learning DSA: Singly Linked List in Python

Linked lists are one of the most fundamental data structures in **Data Structures and Algorithms (DSA)**. Understanding them is crucial for any beginner, especially for exams like PPSC, FPSC, BPSC, or coding interviews.

This guide explains **singly linked lists** with code examples in Python.

---

## 1. What is a Node?

A **node** is the basic building block of a linked list.
Each node contains:

1. **Data** – stores the value
2. **Next** – a reference (pointer) to the next node

The last node points to `None`, indicating the end of the list.

```python
class Node:
    def __init__(self, data, next=None):
        self.data = data
        self.next = next
```

---

## 2. What is a Singly Linked List?

A **singly linked list (SLL)** is a sequence of nodes where each node points to the next node.

* **Head** → points to the first node
* **Tail** → last node whose `next` is `None`
* Supports **dynamic resizing**, **efficient insertions**, and **deletions**

```python
class SinglyLL:
    def __init__(self, head=None):
        self.head = head
```

---

## 3. Inserting a Node

### 3.1 Insert at the End

Steps:

1. Create a new node
2. If the list is empty (`head = None`), make the head point to the new node
3. Otherwise, traverse to the last node and link it to the new node

```python
def insertAtEnd(self, data):
    temp = Node(data)
    if self.head is None:
        self.head = temp
        return
    t1 = self.head
    while t1.next is not None:
        t1 = t1.next
    t1.next = temp
```

---

### 3.2 Insert at the Beginning

Steps:

1. Create a new node
2. Make the new node point to the current head
3. Update head to the new node

```python
def insertAtBeginning(self, data):
    temp = Node(data)
    temp.next = self.head
    self.head = temp
```

---

### 3.3 Insert After a Specific Value (Insert at Position)

Steps:

1. Create a new node
2. Traverse the list to find the node with the value
3. Insert the new node after it
4. If value not found, append at the end

```python
def insertAtPosition(self, data, value_to_insert_after):
    temp = Node(data)

    if self.head is None:
        self.head = temp
        return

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
```

**Example:**

```text
List: 10 → 20 → 30
Insert 15 after 10 → 10 → 15 → 20 → 30
Insert 40 after 30 → 10 → 20 → 30 → 40
Insert 50 after 99 (not found) → append at end → 10 → 20 → 30 → 50
```

---

## 4. Deleting a Node

Steps:

1. Check if the list is empty
2. If the head contains the value → move head to next node
3. Traverse to find the node → update the previous node’s `next` to skip the deleted node

```python
def deleteAtPosition(self, value_to_delete):
    t1 = self.head
    prev = t1

    # Deleting head node
    if t1 is not None and t1.data == value_to_delete:
        self.head = t1.next
        return

    # Traverse to find the node
    while t1 is not None:
        if t1.data == value_to_delete:
            prev.next = t1.next
            return
        prev = t1
        t1 = t1.next
```

---

## 5. Printing the Linked List

Steps:

1. Start from the head
2. Print each node’s data
3. Move to the next node until end (`None`)

```python
def printLL(self):
    temp = self.head
    while temp is not None:
        print(temp.data, end=" ")
        temp = temp.next
    print()
```

---

## 6. Example Usage

```python
obj = SinglyLL()
obj.insertAtEnd(10)
obj.insertAtEnd(20)
obj.insertAtEnd(30)
obj.insertAtBeginning(98)
obj.insertAtPosition(100, 30)
obj.deleteAtPosition(30)

obj.printLL()
```

**Output:**

```
98 10 20 100
```

---

## 7. Key Points to Remember

* `self.head` is a **pointer to the first node**
* Each node has **data** and **next**
* Insertions can be **beginning, middle, or end**
* Deletion requires tracking the **previous node**
* Traversal is needed to access nodes **except head**
