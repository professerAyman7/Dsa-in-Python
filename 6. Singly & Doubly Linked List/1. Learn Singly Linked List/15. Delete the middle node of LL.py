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

    def delete_middle(self):
        # Edge case
        if self._head._next is None:
            return None
        traversal_1 = self._head
        traversal_2 = self._head._next._next
        while traversal_2 is not None and traversal_2._next is not None:
            traversal_1 = traversal_1._next
            traversal_2 = traversal_2._next._next
        traversal_1._next = traversal_1._next._next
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
print(_answer.delete_middle())


'''
Time  Complextiy - O(n/2) - O(n)
Space Complexity - O(1)
'''

