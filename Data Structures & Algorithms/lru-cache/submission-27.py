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

14/12
- Should be okay for this hor.....
- Doing LRU cache....
- Need 4 things....

23/12
- We need 4 things yah, what is it???
- We will do something abou it 
- class
- init
- remove 
- insert

"""


class Node:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.next = None
        self.prev = None

class LRUCache:

    def __init__(self, capacity: int):
        self.cap = capacity 
        self.head = Node(0,0)
        self.tail = Node(0,0)
        self.cache = {}
        self.head.next = self.tail
        self.tail.prev = self.head
        # This shou dbe i t

    def remove(self, node):
        # Remove this node
        node.prev.next = node.next
        node.next.prev = node.prev

    def insert_right(self, node): # We will pass in the node yah 
        # We will insert in the middle 
        # We will insert behind the tail yah 
        self.tail.prev.next = node
        node.next = self.tail
        node.prev = self.tail.prev
        self.tail.prev = node # We cannot do this first, if not pointer will dsiaapeer


    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1

        # Else in the cache
        node = self.cache[key]
        self.remove(node)
        self.insert_right(node)
        return node.value


    def put(self, key: int, value: int) -> None:
        # okay now wad
        if key in self.cache:
            # We will updagtea
            node = self.cache[key]
            node.value = value 
            self.remove(node)
            self.insert_right(node)
            return 

        # Then we wcheck whether got space
        if len(self.cache) >= self.cap:
            # Yes then we will remove '
            lru = self.head.next
            # We will remove from cache and ll
            self.remove(lru)
            del self.cache[lru.key]

        # Then wew ill add inside
        new_node = Node(key, value)
        self.cache[key] = new_node
        # Then we add to ll
        self.insert_right(new_node)

        return         














