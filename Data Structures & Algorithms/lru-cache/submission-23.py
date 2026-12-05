"""
0. Lets just restart this and then we will do read the limitatiosn and rest of figures first 
- Note taht are using doubly linked list for this yah!
- we have to create 4 things plus a hash for this 

1. 



class Node: # We are trying to create a new node for ts
    def __init__(self, key, value):
        self.value = value
        self.key = key
        self.prev = None
        self.next = None


class LRUCache:

    def __init__(self, capacity: int):
        # What are we ininti inside yah? IDK, lets see yah 
        # We will create a tail and head dumy nodes, because we are doing what doubly LL
        self.head, self.tail = Node(0,0), Node(0,0)
        # Then you will connect them 
        self.head.next = self.tail
        self.tail.prev = self.head
        self.cap = capacity
        self.cache = {}
        

    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1
        else:
            # We return the value i nthe cache ig
            node = self.cache[key]
            self.delete(node)
            self.insert(node)
            return node.value

    def put(self, key: int, value: int) -> None:
        # HEre er are create a new node to put in the cache or we update yah, so have to create new Node() and account for LRU
        if key in self.cache:
            # Then we will update the value
            node = self.cache[key]
            node.value = value
            self.delete(node)
            self.insert(node)
            return # We will break here
        
        if len(self.cache) == self.cap:
            lru = self.head.next
            self.delete(lru)
            del self.cache[lru.key]

        node = Node(key, value)
        self.insert(node)
        self.cache[key] = node

    def insert(self, node): # LRU all the way to left, MRU all the way to the right
        # We will attach this current node first then to the rest 
        node.next = self.tail
        node.prev = self.tail.prev
        self.tail.prev.next = node
        self.tail.prev = node
        # SHould be like this 

    def delete(self, node): # Not returnign anything yah
        node.prev.next = node.next
        node.next.prev = node.prev



need to have the 4 things yah 
"""
class Node:
    def __init__(self, key ,value):
        self.key = key 
        self.value = value 
        self.next = None
        self.prev = None


class LRUCache:

    def __init__(self, capacity: int):
        self.cap = capacity 
        self.head = Node(0,0)
        self.tail = Node(0,0)
        self.head.next = self.tail
        self.tail.prev = self.head
        self.cache = {} # We are storing the node inside yah         

    def remove(self, node):
        node.next.prev = node.prev
        node.prev.next = node.next
        # This hsould be it

    def insert_right(self,node):
        self.tail.prev.next = node # because we need the prv
        node.prev = self.tail.prev
        node.next = self.tail
        self.tail.prev = node # this has to be the last


    def get(self, key: int) -> int:
        # Ooay 
        if key not in self.cache:
            return -1

        # Then esle we will return value and upadte to right
        node = self.cache[key] # we got the node
        value = node.value

        # revently used
        self.remove(node)
        self.insert_right(node)
        return value        

    def put(self, key: int, value: int) -> None:
        
        # okay pyt, 
        if key in self.cache:
            # Then we will update 
            node = self.cache[key]
            node.value = value
            self.remove(node)
            self.insert_right(node)
            return 

        # not inside check for cap, and remove lru and add the new one
        if len(self.cache) == self.cap: # at the limit
            lru_node= self.head.next
            self.remove(lru_node)
            del self.cache[lru_node.key]

        # If still got space at to teh right side yah 
        new_node = Node(key, value)
        self.insert_right(new_node)
        self.cache[key] = new_node
        return 
