# Brute Solution
class Node:
    def __init__(self, value):
        self._value = value
        self._next = None


class SinglyLinkedList:
    def __init__(self):
        self._head = None

    def append(self, value):
        _newNode = Node(value)
        if self._head is None:
            self._head = _newNode
        else:
            _current = self._head
            while _current._next is not None:
                _current = _current._next
            _current._next = _newNode

    def linkedListCycle_startPoint(self):
        _traversal = self._head
        _myset = set()
        while _traversal is not None:
            if _traversal in _myset:
                return _traversal._value
            else:
                _myset.add(_traversal)
                _traversal = _traversal._next
        return None


_answer = SinglyLinkedList()
_answer.append(10)
_answer.append(20)
_answer.append(30)
_answer.append(40)
_answer.append(50)
_answer.append(60)

# NOTE - These lines for making the answer come true - this connects the last node of the singlylinkedlist with the 3rd node 
# _current = _answer._head
# while _current._next is not None:
#     _current = _current._next
# _current._next = _answer._head._next._next

print(_answer.linkedListCycle_startPoint())


'''
Time and Space Complexity of finding the start point of the cycle in LL - only
Time  Complexity - O(n)
Space Complexity - O(n)
'''