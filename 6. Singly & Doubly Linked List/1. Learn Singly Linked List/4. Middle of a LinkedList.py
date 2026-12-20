class Node:
    def __init__(self, value):
        self._value = value
        self._next  = None
        
class SinglyLinkedList:
    def __init__(self):
        self.head = None

    def append(self, value):
        _newNode = Node(value)
        if self.head == None:
            self.head = _newNode
        else:
            _current = self.head
            while _current._next is not None:
                _current = _current._next
            _current._next = _newNode

    def middleElement(self):
            _count = 0
            _traversal = self.head
            while _traversal is not None:
                _traversal = _traversal._next
                _count    += 1
            _traversal = self.head
            for _ in range(_count // 2):
                _traversal = _traversal._next
            return _traversal._value
_answer = SinglyLinkedList()
_answer.append(10)
_answer.append(20)
_answer.append(30)
_answer.append(40)
_answer.append(50)
_answer.append(60)
print(_answer.middleElement())


'''
Time and Space Complexity of finding the middle part - only
Time  Complexity - O(n + n/2) - O(n)
Space Complexity - O(1)
'''
