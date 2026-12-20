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
        slow = self.head
        fast = self.head
        while fast != None and fast._next != None:
            slow = slow._next
            fast = fast._next._next
        return slow._value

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
Time  Complexity - O(n/2) - O(n)
Space Complexity - O(1)
'''


