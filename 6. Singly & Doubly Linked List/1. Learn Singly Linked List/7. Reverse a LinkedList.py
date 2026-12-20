class Node:
    def __init__(self, value):
        self._value = value
        self._next = None


class SinglyLinkedList:
    def __init__(self):
        self._head = None

    def append(self, value):
        _newNode = Node(value)
        if self._head == None:
            self._head = _newNode
        else:
            _current = self._head
            while _current._next is not None:
                _current = _current._next
            _current._next = _newNode

    def reverseLinkedList(self):
        _previous = None
        _traversal = self._head
        while _traversal is not None:
            _front = _traversal._next
            _traversal._next = _previous
            _previous = _traversal
            _traversal = _front
        self._head = _previous
        # return self._head._value

        # This is just to print the reversed singly linked list - not including its "Time Complexity"
        _traversal = self._head
        while _traversal is not None:
            print(_traversal._value, end=" ")
            _traversal = _traversal._next


_answer = SinglyLinkedList()
_answer.append(10)
_answer.append(20)
_answer.append(30)
_answer.append(40)
_answer.append(50)
_answer.append(60)
print(_answer.reverseLinkedList())


'''
Time and Space Complexity of finding the reversing part - only
Time  Complexity - O(n)
Space Complexity - O(1)
'''

