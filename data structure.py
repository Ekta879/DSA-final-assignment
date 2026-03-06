array = [10, 20, 30, 40, 50]
print("Array retrieval at index 3:", array[3])  # O(1) access

class Node:
    def __init__(self, data):  
        self.data = data
        self.next = None

head = Node(10)
current = head
for value in [20, 30, 40, 50]:
    current.next = Node(value)
    current = current.next


def get_linked_list_value(head, index):
    current = head
    count = 0
    while current:
        if count == index:
            return current.data
        current = current.next
        count += 1
    return None  # Index out of bounds


print("Linked list retrieval at index 3:", get_linked_list_value(head, 3))  # O(n) access


# Array (Python list)
array = [10, 20, 30, 40, 50]
# Delete value 30 (requires shifting elements)
array.remove(30)  # O(n) time complexity
print("Array after deletion:", array)


# Linked List
class Node:
    def __init__(self, data):  # ✅ corrected constructor
        self.data = data
        self.next = None


# Create linked list: 10 -> 20 -> 30 -> 40 -> 50
head = Node(10)
current = head
for value in [20, 30, 40, 50]:
    current.next = Node(value)
    current = current.next


# Function to delete a node with a given value
def delete_node(head, value):
    if head is None:
        return None
    if head.data == value:
        return head.next  # Remove head
    current = head
    while current.next:
        if current.next.data == value:
            current.next = current.next.next  # Bypass the node
            return head
        current = current.next
    return head  # Value not found


head = delete_node(head, 30)

# Print linked list after deletion
current = head
print("Linked list after deletion:", end=" ")
while current:
    print(current.data, end=" -> ")
    current = current.next
