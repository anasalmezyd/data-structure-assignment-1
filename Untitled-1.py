# ============================================
# ANAS ALMEZYD 2110206518
# WEEK 1: ARRAY OPERATIONS
# ============================================

class ArrayOperations:
    def __init__(self):
        self.arr = []
    
    def traverse(self):
        """O(n) - Print all elements"""
        print("Array traversal:")
        for i, element in enumerate(self.arr):
            print(f"Index {i}: {element}")
    
    def insert_at_end(self, element):
        """O(1) - Insert at end"""
        self.arr.append(element)
        print(f"Inserted {element} at end")
    
    def insert_at_position(self, element, position):
        """O(n) - Insert at specific position"""
        if 0 <= position <= len(self.arr):
            self.arr.insert(position, element)
            print(f"Inserted {element} at position {position}")
        else:
            print("Invalid position")
    
    def delete_at_position(self, position):
        """O(n) - Delete at specific position"""
        if 0 <= position < len(self.arr):
            deleted = self.arr.pop(position)
            print(f"Deleted {deleted} from position {position}")
        else:
            print("Invalid position")
    
    def search(self, element):
        """O(n) - Search for element"""
        try:
            index = self.arr.index(element)
            print(f"Element {element} found at index {index}")
            return index
        except ValueError:
            print(f"Element {element} not found")
            return -1


# ============================================
# WEEK 3: LINKED LIST OPERATIONS
# ============================================

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None
    
    def traverse(self):
        """O(n) - Traverse and print all elements"""
        current = self.head
        print("Linked List: ", end="")
        while current:
            print(f"{current.data} -> ", end="")
            current = current.next
        print("None")
    
    def insert_at_front(self, data):
        """O(1) - Insert at beginning"""
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node
        print(f"Inserted {data} at front")
    
    def insert_at_end(self, data):
        """O(n) - Insert at end"""
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            return
        
        current = self.head
        while current.next:
            current = current.next
        current.next = new_node
        print(f"Inserted {data} at end")
    
    def insert_at_position(self, data, position):
        """O(n) - Insert at specific position"""
        if position == 0:
            self.insert_at_front(data)
            return
        
        new_node = Node(data)
        current = self.head
        for i in range(position - 1):
            if not current:
                print("Position out of bounds")
                return
            current = current.next
        
        new_node.next = current.next
        current.next = new_node
        print(f"Inserted {data} at position {position}")
    
    def delete_at_front(self):
        """O(1) - Delete from beginning"""
        if not self.head:
            print("List is empty")
            return
        deleted = self.head.data
        self.head = self.head.next
        print(f"Deleted {deleted} from front")
    
    def delete_at_end(self):
        """O(n) - Delete from end"""
        if not self.head:
            print("List is empty")
            return
        
        if not self.head.next:
            deleted = self.head.data
            self.head = None
            print(f"Deleted {deleted} from end")
            return
        
        current = self.head
        while current.next.next:
            current = current.next
        deleted = current.next.data
        current.next = None
        print(f"Deleted {deleted} from end")


# ============================================
# WEEK 4: DOUBLY LINKED LIST OPERATIONS
# ============================================

class DNode:
    def __init__(self, data):
        self.data = data
        self.next = None
        self.prev = None

class DoublyLinkedList:
    def __init__(self):
        self.head = None
    
    def add_element_at_end(self, data):
        """O(n) - Add element at end of doubly linked list"""
        new_node = DNode(data)
        
        if not self.head:
            self.head = new_node
            return
        
        current = self.head
        while current.next:
            current = current.next
        
        current.next = new_node
        new_node.prev = current
        print(f"Added {data} at end")
    
    def delete_all_recursive(self, node=None):
        """O(n) - Recursively delete all elements"""
        if node is None:
            node = self.head
        
        if node is None:
            print("All elements deleted")
            return
        
        next_node = node.next
        print(f"Deleting {node.data}")
        del node
        
        if next_node:
            self.delete_all_recursive(next_node)
        else:
            self.head = None
    
    def insert_between(self, data, after_value):
        """O(n) - Insert element between elements"""
        new_node = DNode(data)
        
        current = self.head
        while current:
            if current.data == after_value:
                new_node.next = current.next
                new_node.prev = current
                
                if current.next:
                    current.next.prev = new_node
                
                current.next = new_node
                print(f"Inserted {data} after {after_value}")
                return
            current = current.next
        
        print(f"Value {after_value} not found")
    
    def traverse(self):
        """O(n) - Traverse doubly linked list"""
        current = self.head
        print("Doubly Linked List: ", end="")
        while current:
            print(f"{current.data} <-> ", end="")
            current = current.next
        print("None")


# ============================================
# CIRCULAR LINKED LIST
# ============================================

class CircularLinkedList:
    def __init__(self):
        self.head = None
    
    def insert(self, data):
        """O(n) - Insert in circular linked list"""
        new_node = Node(data)
        
        if not self.head:
            self.head = new_node
            new_node.next = self.head
            return
        
        current = self.head
        while current.next != self.head:
            current = current.next
        
        current.next = new_node
        new_node.next = self.head
    
    def traverse(self):
        """O(n) - Traverse circular linked list"""
        if not self.head:
            return
        
        current = self.head
        print("Circular Linked List: ", end="")
        while True:
            print(f"{current.data} -> ", end="")
            current = current.next
            if current == self.head:
                print(f"(back to {self.head.data})")
                break


# ============================================
# SORTING ALGORITHMS COMPARISON
# ============================================

def bubble_sort_regular(arr):
    """O(n²) - Bubble sort for regular list"""
    n = len(arr)
    for i in range(n):
        for j in range(0, n-i-1):
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
    return arr

def bubble_sort_linked_list(ll):
    """O(n²) - Bubble sort for linked list (more complex)"""
    if not ll.head:
        return
    
    swapped = True
    while swapped:
        swapped = False
        current = ll.head
        
        while current.next:
            if current.data > current.next.data:
                current.data, current.next.data = current.next.data, current.data
                swapped = True
            current = current.next


# ============================================
# WEEK 5: SHUNTING YARD ALGORITHM (INFIX TO POSTFIX)
# ============================================

def shunting_yard(expression):
    """
    Convert infix to postfix using Shunting Yard Algorithm
    Examples:
    - a*b+c -> ab*c+
    - (a+b)*c -> ab+c*
    """
    precedence = {'+': 1, '-': 1, '*': 2, '/': 2, '^': 3}
    output = []
    operator_stack = []
    
    for char in expression:
        if char.isalnum():  # Operand
            output.append(char)
        elif char == '(':
            operator_stack.append(char)
        elif char == ')':
            while operator_stack and operator_stack[-1] != '(':
                output.append(operator_stack.pop())
            operator_stack.pop()  # Remove '('
        elif char in precedence:  # Operator
            while (operator_stack and 
                   operator_stack[-1] != '(' and
                   precedence.get(operator_stack[-1], 0) >= precedence[char]):
                output.append(operator_stack.pop())
            operator_stack.append(char)
    
    while operator_stack:
        output.append(operator_stack.pop())
    
    return ''.join(output)


# ============================================
# WEEK 11: GRAPH CLUSTERING
# ============================================

class Graph:
    def __init__(self):
        self.graph = {}
    
    def add_edge(self, u, v):
        """Add edge to graph"""
        if u not in self.graph:
            self.graph[u] = []
        if v not in self.graph:
            self.graph[v] = []
        self.graph[u].append(v)
        self.graph[v].append(u)
    
    def dfs(self, node, visited, cluster):
        """Depth-first search for clustering"""
        visited.add(node)
        cluster.append(node)
        
        for neighbor in self.graph.get(node, []):
            if neighbor not in visited:
                self.dfs(neighbor, visited, cluster)
    
    def find_clusters(self):
        """
        Find all connected components (clusters) in graph
        Uses DFS to identify separate clusters
        """
        visited = set()
        clusters = []
        
        for node in self.graph:
            if node not in visited:
                cluster = []
                self.dfs(node, visited, cluster)
                clusters.append(cluster)
        
        return clusters
    
    def separate_clusters(self):
        """Display separated clusters"""
        clusters = self.find_clusters()
        print(f"Found {len(clusters)} cluster(s):")
        for i, cluster in enumerate(clusters, 1):
            print(f"Cluster {i}: {cluster}")
        return clusters


# ============================================
# DEMONSTRATION
# ============================================

if __name__ == "__main__":
    print("=" * 50)
    print("WEEK 1: ARRAY OPERATIONS")
    print("=" * 50)
    arr_ops = ArrayOperations()
    arr_ops.insert_at_end(10)
    arr_ops.insert_at_end(20)
    arr_ops.insert_at_end(30)
    arr_ops.traverse()
    arr_ops.insert_at_position(15, 1)
    arr_ops.traverse()
    
    print("\n" + "=" * 50)
    print("WEEK 3: LINKED LIST OPERATIONS")
    print("=" * 50)
    ll = LinkedList()
    ll.insert_at_end(1)
    ll.insert_at_end(2)
    ll.insert_at_end(3)
    ll.traverse()
    ll.insert_at_front(0)
    ll.traverse()
    
    print("\n" + "=" * 50)
    print("WEEK 4: DOUBLY LINKED LIST")
    print("=" * 50)
    dll = DoublyLinkedList()
    dll.add_element_at_end(10)
    dll.add_element_at_end(20)
    dll.add_element_at_end(30)
    dll.traverse()
    dll.insert_between(25, 20)
    dll.traverse()
    
    print("\n" + "=" * 50)
    print("WEEK 5: SHUNTING YARD ALGORITHM")
    print("=" * 50)
    expr1 = "a*b+c"
    expr2 = "(a+b)*c"
    print(f"{expr1} -> {shunting_yard(expr1)}")
    print(f"{expr2} -> {shunting_yard(expr2)}")
    
    print("\n" + "=" * 50)
    print("WEEK 11: GRAPH CLUSTERING")
    print("=" * 50)
    g = Graph()
    # Cluster 1
    g.add_edge(1, 2)
    g.add_edge(2, 3)
    # Cluster 2
    g.add_edge(4, 5)
    # Cluster 3 (isolated)
    g.add_edge(6, 7)
    g.add_edge(7, 8)
    
    g.separate_clusters()