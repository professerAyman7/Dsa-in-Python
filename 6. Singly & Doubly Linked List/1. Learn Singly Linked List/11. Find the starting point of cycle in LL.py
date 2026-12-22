# Optimal Solution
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
        _traversal1 = self._head
        _traversal2 = self._head 
        while _traversal2 is not None and _traversal2._next is not None:
            _traversal1 = _traversal1._next
            _traversal2 = _traversal2._next._next
            if _traversal1 == _traversal2:
                _traversal1 = self._head
                while _traversal1 != _traversal2:
                    _traversal1 = _traversal1._next
                    _traversal2 = _traversal2._next
                # can return _traversal1 or _traversal2
                # returning the address
                return _traversal1

                # returning the value
                # return _traversal2._value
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
Space Complexity - O(1)
'''

