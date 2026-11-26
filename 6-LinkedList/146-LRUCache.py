# [MED-HARD] -> TRICKY QUESTION
# Data structure context
# Have a hashmap with key: Node(VALUE will be a pointer to the node)
# To handle the order of the priority order have a double linked list, where 
# inserting and deleting is O(1) time. Have Right node and Left node in this structure(Left<->Right)

# When data is inserted into the hashtable, value pointer will point to the node and node will inserted before right cuz its
# most recented node. when updating a val, delete it and insert the node before right to keep priority
# when size>k, delete the left.next node since it's not used or updated.
from collections import defaultdict
class Node:
    def __init__(self, key, value):
        self.key = key
        self.value = value

        self.prev = self.next = None

class LRUCache:
    def __init__(self, capacity: int):
        self.cache = {}
        self.size = capacity
        # Least recented used node
        self.left = Node(0,0)
        # Most recented used node
        self.right = Node(0,0)

        # Initial setup (Left <-> Right) doubly linked
        self.left.next = self.right
        self.right.prev = self.left

    # This will insert node just before right
    # For single linked list, we have to trasverse it(n time) and insert before right
    # but here, since self.right is avaiable and it's doubly linked, you can just go one back and insert in O(1) time[IMP]
    def append(self, node):
        head = self.right
        head = head.prev
        after = head.next
        head.next = node
        node.prev = head
        node.next = after
        after.prev = node
        return node
    
    # since it's doubly linked list, it's O(1) time and initial case is (left-node-right) so no need of handling edge cases
    def remove(self, node):
        before = node.prev
        after = node.next
        before.next = after
        after.prev = before
    
    # For Get, return hashtable(key).val since value is a node but, we have to move node to most recented used so, we delete the node and append it before right node. [GENERAL LOGIC]if we keep doing this then, all recented used nodes will move towards right and LRU node will be in the left
    def get(self, key: int) -> int:
        if key in self.cache:
            self.remove(self.cache[key])
            self.append(self.cache[key])
            return self.cache[key].value
        return -1
        
    # For Put, 2 cases, 
    # Case 1 - if key exists, just update the value but we should also 
    # update the priority also so, remove(node) and append it before 
    # right with new value. make sure to link it to hashTable[key] = new node inserted
    # Case 2 - if key does not exist, append new node before right and link it to the hashTable, hashTable[key] = new node

    # Main logic of this question -> if size of hashTable > capacity 
    # then, delete self.left.next node and delete it's hashTable record
    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.remove(self.cache[key])
            node = self.append(Node(key, value))
            self.cache[key] = node
        else:
            self.cache[key] = Node(key, value)
            self.append(self.cache[key])
        
        if len(self.cache) > self.size:
            LRU = self.left.next
            self.remove(LRU)
            del self.cache[LRU.key]

# Other Attempt
# Double Linked List Node
class ListNode:
    def __init__(self, key, val, left=None, right=None):
        self.key = key
        self.val = val
        self.left = None
        self.right = None

class LRUCache:
    def __init__(self, capacity: int):
        self.hashTable = defaultdict(ListNode)
        self.size = capacity

        self.right_dummy = ListNode(-1,-1)
        self.left_dummy = ListNode(-1,-1)
        self.right_dummy.left = self.left_dummy
        self.left_dummy.right = self.right_dummy
    
    def add_right(self, node):
        t1 = self.right_dummy
        t2 = self.right_dummy.left

        t2.right = node
        node.left = t2
        node.right = t1
        t1.left = node
    
    def remove_node(self, node):
        t1 = node
        t2 = node.left
        t3 = node.right

        t2.right = t3
        t3.left = t2
        t1.left = None
        t1.right = None
        
        return node

    def get(self, key: int) -> int:
        if key in self.hashTable:
            node = self.hashTable[key]
            res = self.remove_node(node)
            self.add_right(res)
            return res.val
        return -1

    def put(self, key: int, value: int) -> None:
        new_node = ListNode(key, value)
        if key not in self.hashTable:
            self.hashTable[key] = new_node
            self.add_right(new_node)
            if len(self.hashTable) > self.size:
                node = self.left_dummy.right
                self.remove_node(node)
                del self.hashTable[node.key]
        else:
            node = self.hashTable[key]
            self.remove_node(node)
            self.add_right(new_node)
            self.hashTable[key] = new_node

# Call the test function
if __name__ == "__main__":
    lRUCache = LRUCache(2)
    lRUCache.put(1, 1) # cache is {1=1}
    lRUCache.put(2, 2) # cache is {1=1, 2=2}
    lRUCache.get(1)    # return 1
    lRUCache.put(3, 3) # LRU key was 2, evicts key 2, cache is {1=1, 3=3}
    lRUCache.get(2)    # returns -1 (not found)
    lRUCache.put(4, 4) # LRU key was 1, evicts key 1, cache is {4=4, 3=3}
    lRUCache.get(1)    # return -1 (not found)
    lRUCache.get(3)    # return 3
    lRUCache.get(4)    # return 4
        
        