class Node:
    def __init__(self, value):
        self._value = value
        self._next = None


_node1 = Node(10)
_node2 = Node(20)
_node3 = Node(30)
_node4 = Node(40)

_node1._next = _node2
_node2._next = _node3
_node3._next = _node4

# This will print the address
print(f"This is an object that's why it will print an address{_node1}")
print(f"This is an object that's why it will print an address{_node2}")

# How to print the value
print(f"This will print the value {_node1._value}")

# This will print the address
print(f"This will print the address {_node2}")
print(f"This will print the address {_node1._next}")


# This will print the value
print(f"This will print the address {_node1._next._value}")
print(f"This will print the address {_node1._next._next._next._value}")
