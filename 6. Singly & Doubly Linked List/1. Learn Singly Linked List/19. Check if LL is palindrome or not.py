# Optimal Solution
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

    def reverse_LL(self, slow_pointer):
        previous_pointer = None
        traversal_pointer = slow_pointer

        while traversal_pointer is not None:
            next_pointer = traversal_pointer._next
            traversal_pointer._next = previous_pointer
            previous_pointer = traversal_pointer
            traversal_pointer = next_pointer

        return previous_pointer

    def check_palindrome(self):
        if self._head._next is None:
            return True

        # Initializeing both at head because - This can cause an error if your linked list has fewer than 3 nodes.
        slow_pointer = self._head
        fast_pointer = self._head

        while fast_pointer._next is not None and fast_pointer._next._next:
            slow_pointer = slow_pointer._next
            fast_pointer = fast_pointer._next._next

        new_reversed_half_LL_head = self.reverse_LL(slow_pointer._next)

        check_1 = self._head
        check_2 = new_reversed_half_LL_head

        while check_2 is not None:
            if check_1._value != check_2._value:
                return False
            check_1 = check_1._next
            check_2 = check_2._next

        # This because the original LL gets altered
        self.reverse_LL(new_reversed_half_LL_head)
        _traversal = self._head
        while _traversal is not None:
            print(_traversal._value, end=" ")
            _traversal = _traversal._next
        return True


_answer = SinglyLinkedList()
_answer.append(10)
_answer.append(20)
_answer.append(30)
_answer.append(40)
_answer.append(50)
_answer.append(60)
_answer.append(60)
_answer.append(50)
_answer.append(40)
_answer.append(30)
_answer.append(20)
_answer.append(10)
print(_answer.check_palindrome())


"""
Time  Complextiy - O(2n) - similar to - O(n)
Space Complextiy - O(1)
"""