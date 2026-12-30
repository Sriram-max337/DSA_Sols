class Node:
    def __init__(self, key: int = 0, val: int = 0):
        self.key = key
        self.val = val
        self.prev = None
        self.next = None


class LRUCache:
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.HM = {}

        # head.next = least recently used, tail.prev = most recently used
        self.head = Node()
        self.tail = Node()
        self.head.next = self.tail
        self.tail.prev = self.head

    def _remove(self, node: Node) -> None:
        prev_node = node.prev
        next_node = node.next
        prev_node.next = next_node
        next_node.prev = prev_node

    def _insert_mru(self, node: Node) -> None:
        prev_node = self.tail.prev
        prev_node.next = node
        node.prev = prev_node
        node.next = self.tail
        self.tail.prev = node

    def get(self, key: int) -> int:
        if key not in self.HM:
            return -1
        node = self.HM[key]
        self._remove(node)
        self._insert_mru(node)
        return node.val

    def put(self, key: int, value: int) -> None:
        if key in self.HM:
            node = self.HM[key]
            node.val = value
            self._remove(node)
            self._insert_mru(node)
            return

        node = Node(key, value)
        self.HM[key] = node
        self._insert_mru(node)

        if len(self.HM) > self.capacity:
            lru = self.head.next
            self._remove(lru)
            del self.HM[lru.key]
