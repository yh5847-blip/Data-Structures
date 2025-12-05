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

    def sortList(self):
        # TODO: Please write your code here
        def getListlength(head):
            l = 0
            while head:
                l += 1
                head = head._next
            return l

        # 如果链表长度 <= size，不做操作，返回空节点
        # 如果链表长度>size,分割出链表的前size个节点，断开连接，并返回剩余链表的头节点

        def splitlist(head, size):
            cur = head
            for _ in range(size - 1):
                if cur is None:
                    break
                cur = cur._next
            # 链表长度<=size
            if cur is None or cur._next is None:
                return None

            next_head = cur._next
            cur._next = None
            return next_head

        def mergeTwoLists(list1, list2):
            cur = dummy = self.Node()
            while list1 and list2:
                if list1._element < list2._element:
                    cur._next = list1
                    list1 = list1._next
                else:
                    cur._next = list2
                    list2 = list2._next
                cur = cur._next
            cur._next = list1 or list2  # 拼接剩余链表
            while cur._next:
                cur = cur._next
            # 返回合并后链表的首、尾节点
            return dummy._next, cur

        length = getListlength(self._head)
        dummy = self.Node(next=self._head)
        step = 1
        while step < length:
            new_list_tail = dummy
            cur = dummy._next
            while cur:
                head1 = cur
                head2 = splitlist(head1, step)
                cur = splitlist(head2, step)
                head, tail = mergeTwoLists(head1, head2)
                new_list_tail._next = head
                new_list_tail = tail
            step *= 2
        self._head = dummy._next


def main():
    ls1 = SingleLinkedList()
    ls1.insertAtFirst(3)
    ls1.insertAtFirst(2)
    ls1.insertAtFirst(6)
    ls1.insertAtFirst(5)

    print(ls1)  # Should print: Head-->5-->6-->2-->3-->None
    ls1.sortList()
    print(ls1)  # Should print: Head-->2-->3-->5-->6-->None


if __name__ == "__main__":
    main()
