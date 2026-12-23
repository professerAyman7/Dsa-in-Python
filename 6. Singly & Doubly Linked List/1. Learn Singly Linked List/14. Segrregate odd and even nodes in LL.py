class Node:
    def __init__(self, value):
        self._value = value
        self._next  = None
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
    def odd_even(self):
        # Edge case
        if self._head is None or self._head._next is None:
            return self._head

        _odd  = self._head
        _even = self._head._next
        even_head = _even
        while _even is not None and _even._next is not None:
            _odd._next  = _odd._next._next
            _odd        = _odd._next
            _even._next = _even._next._next
            _even       = _even._next
        _odd._next       = even_head
        return self._head

        # This to display the new LL
        # _traversal = self._head
        # while _traversal is not None:
        #     print(_traversal._value, end=" ")
        #     _traversal = _traversal._next
    
_answer = SinglyLinkedList()
_answer.append(10)
_answer.append(20)
_answer.append(30)
_answer.append(40)
_answer.append(50)
_answer.append(60)
print(_answer.odd_even())


'''
Time  Complexity - O(n/2) - O(n)
Space Complexity - O(1)
'''


