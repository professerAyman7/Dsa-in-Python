# Brute Solution
class Node:
    def __init__(self, value):
        self._value = value
        self._next = None


class SinglyLinkedList:
    def __init__(self):
        self._head = None

    def append(self, value):
        new_node = Node(value)
        if self._head == None:
            self._head = new_node
        else:
            _current = self._head
            while _current._next is not None:
                _current = _current._next
            _current._next = new_node

    def check_palindrome(self):
        my_stack = []
        traversal_1 = self._head
        while traversal_1 is not None:
            my_stack.append(traversal_1._value)
            traversal_1 = traversal_1._next
        traversal_1 = self._head
        while traversal_1 is not None:
            popped_element = my_stack.pop()
            if popped_element != traversal_1._value:
                return False
            traversal_1 = traversal_1._next
        return True


_answer = SinglyLinkedList()
_answer.append(10)
_answer.append(20)
_answer.append(30)
_answer.append(40)
_answer.append(50)
_answer.append(60)
_answer.append(50)
_answer.append(40)
_answer.append(30)
_answer.append(20)
_answer.append(10)
print(_answer.check_palindrome())


'''
Time  Complexity - O(2n) - similar to - O(n)
Space Complexity - O(n)
'''