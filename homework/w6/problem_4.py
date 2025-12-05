class SingleLinkedList:
    class Node:
        def __init__(self, element=None, next=None):
            self._element = element
            self._next = next

    def __init__(self):
        self._head = None
        self._size = 0

    def __len__(self):
        return self._size

    def is_empty(self):
        return self._size == 0

    def insertAtFirst(self, e):
        newNode = self.Node(e, self._head)
        self._head = newNode
        self._size += 1

    def deleteFirst(self):
        if self.is_empty():
            raise Exception('LinkedList is empty')
        answer = self._head._element
        self._head = self._head._next
        self._size -= 1
        return answer

    def deleteLast(self):
        if self.is_empty():
            raise Exception('LinkedList is empty')
        prv = None
        cur = self._head
        while cur._next is not None:
            cur = cur._next
            prv = prv._next if prv is not None else self._head
        if prv is None:
            self._head = None
        else:
            prv._next = None
        self._size -= 1
        return cur._element

    def unOrderedSearch(self, target):
        currNode = self._head
        while currNode is not None and currNode._element != target:
            currNode = currNode._next
        return currNode is not None

    def __str__(self):
        result = "Head-->"
        currNode = self._head
        while currNode is not None:
            result += str(currNode._element) + "-->"
            currNode = currNode._next
        return result + "None"

    def isPalindrome(self):
        # TODO: Please write your code here
        #检查是否回文
        #从中间开始，反转后半段linked list，从后和从前比较
        slow=self._head
        fast=self._head
        while fast and fast._next:
            slow= slow._next
            fast = fast._next._next
        mid=slow
        pre=None
        cur=mid
        while cur:
            nxt= cur._next
            cur._next=pre
            pre=cur
            cur=nxt
        head2=pre
        head1=self._head

        while head1 and head2:
            if head1._element != head2._element:
                return False
            head1= head1._next
            head2= head2._next
        return True


def main():
    ls1 = SingleLinkedList()
    ls1.insertAtFirst(1)
    ls1.insertAtFirst(2)
    ls1.insertAtFirst(2)
    ls1.insertAtFirst(1)

    print(ls1)  # Should print: Head-->1-->2-->2-->1-->None
    print(ls1.isPalindrome())  # Should print: True


if __name__ == "__main__":
    main()
