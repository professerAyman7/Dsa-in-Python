class Node:
    def __init__(self, value):
        self._value = value
        self._next = None


class SinglyLinkedList:

    def __init__(self):
        self._head = None

    # Time  Complexity - O(n) - n is the number of nodes
    # Space Complexity - O(1)
    def append(self, value):
        _newNode = Node(value)

        # If the singly linked list empty or not
        if self._head == None:
            self._head = _newNode
        else:
            _current = self._head
            while _current._next is not None:
                _current = _current._next
            _current._next = _newNode

    # Time  Complexity - O(n) - n is the number of nodes
    # Space Complexity - O(1)
    def traversal(self):
        if not self._head:
            print("Singly Linked List is Empty")
        else:
            _current = self._head
            while _current is not None:
                print(f"{_current._value}", end=" ")
                _current = _current._next

    # Time  Complexity - O(n) - n is the number of nodes
    # Space Complexity - O(1)
    def insertAtSpecificPosition(self, value, position):
        _newNode = Node(value)
        if position == 0:
            _newNode._next = self._head
            self._head = _newNode
        else:
            _current = self._head
            _previous = None
            count = 0
            while _current is not None and count < position:
                _previous = _current
                _current = _current._next
                count += 1
            _previous._next = _newNode
            _newNode._next = _current

    # Time  Complexity - O(n) - n is the number of nodes
    # Space Complexity - O(1)
    def delete(self, value):
        if self._head is None:
            print("Singly Linked List Is Empty")
            return

        _temp = self._head
        if _temp._next is not None:
            if _temp._value == value:
                self._head = self._head._next
                return
            else:
                found = False
                _previous = None
                while _temp is not None:
                    if _temp._value == value:
                        found = True
                        break
                    _previous = _temp
                    _temp = _temp._next
                if found:
                    _previous._next = _temp._next
                else:
                    print("Node not found")
        else:
            if _temp._value == value:
                self._head = None
            else:
                print("Node not found")


_answer = SinglyLinkedList()
# _answer.traversal()
# print()
_answer.append(10)
# _answer.append(20)
# _answer.append(30)
# _answer.append(40)
# _answer.traversal()
_answer.delete(10)
_answer.traversal()
# print()


