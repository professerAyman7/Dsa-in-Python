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

    def remove_nth_node(self, k):
        _traversal = self._head
        _count = 0
        while _traversal is not None:
            _count += 1
            _traversal = _traversal._next

        # Edge case
        if _count == k:
            self._head = self._head._next
            return self._head
        
        position_to_stop = _count - k
        _traversal = self._head
        _newCount = 1
        while _newCount < position_to_stop:
            _newCount += 1
            _traversal = _traversal._next
        _traversal._next = _traversal._next._next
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
print(_answer.remove_nth_node(2))


'''
Time  Complexity - O(2n) - O(n)
Space Complexity - O(1)
'''

