class Empty(Exception):
    pass


class LinkQueue:
    __slots__ = "_head", "_tail", "_size"

    class _Node:
        __slots__ = "_element", "_next"

        def __init__(self, element, next):
            self._element = element
            self._next = next

    def __init__(self):
        self._head = None
        self._tail = None
        self._size = 0

    def __len__(self):
        return self._size

    def is_empty(self):
        return self._size == 0

    def first(self):
        if self.is_empty():
            raise Empty("Queue is empty")
        return self._head._element

    def dequeue(self):
        if self.is_empty():
            raise Empty("Queue is empty")
        answer = self._head._element
        self._head = self._head._next
        self._size -= 1
        if self.is_empty():
            self._tail = None
        return answer

    def enqueue(self, item):
        newest = self._Node(item, None)
        if self.is_empty():
            self._head = newest
        else:
            self._tail._next = newest
        self._tail = newest
        self._size += 1


class Tree:
    class Position:

        def element(self):
            raise NotImplementedError("must be implemented by subclass")

        def __eq__(self, other):
            raise NotImplementedError("must be implemented by subclass")

        def __ne__(self, other):
            return not (self == other)

    def root(self):
        raise NotImplementedError("must be implemented by subclass")

    def parent(self, p):
        return NotImplementedError("must be implemented by subclass")

    def num_children(self, p):
        raise NotImplementedError("must be implemented by subclass")

    def children(self, p):
        raise NotImplementedError("must be implemented by subclass")

    def __len__(self):
        raise NotImplementedError("must be implemented by subclass")

    def is_root(self, p):
        return self.root() == p

    def is_leaf(self, p):
        return self.num_children(p) == 0

    def is_empty(self):
        return len(self) == 0

    def depth(self, p):
        if self.is_root(p):
            return 0
        else:
            return 1 + self.depth(self.parent(p))

    def _height1(self):
        return max(self.depth(p) for p in self.positions() if self.is_leaf(p))

    def _height2(self, p):
        if self.is_leaf(p):
            return 0
        else:
            return 1 + max(self._height2(c) for c in self.children(p))

    def height(self, p=None):
        if p is None:
            p = self.root()
        return self._height2(p)

    def __iter__(self):
        for p in self.positions():
            yield p.element()

    def postorder(self):
        if not self.is_empty():
            for p in self._subtree_postorder(self.root()):
                yield p

    def _subtree_postorder(self, p):
        for c in self.children(p):
            for other in self._subtree_postorder(c):
                yield other
        yield p

    def positions(self):
        return self.breadthfirst()

    def breadthfirst(self):
        if self.is_empty():
            raise Empty("tree is None")
        else:
            queue = LinkQueue()
            queue.enqueue(self.root())
            while len(queue) != 0:
                node = queue.dequeue()
                yield node
                for children in self.children(node):
                    queue.enqueue(children)


class BinaryTree(Tree):

    def left(self, p):
        raise NotImplementedError("must be implemented by subclass")

    def right(self, p):
        raise NotImplementedError("must be implemented by subclass")

    def sibling(self, p):
        parent = self.parent(p)
        if parent is None:
            return None
        else:
            if p == self.left(parent):
                return self.right(parent)
            else:
                return self.left(parent)

    def children(self, p):
        if self.left(p) is not None:
            yield self.left(p)
        if self.right(p) is not None:
            yield self.right(p)


class LinkedBinaryTree(BinaryTree):
    class _Node:
        __slots__ = "_element", "_parent", "_left", "_right"

        def __init__(self, element, parent=None, left=None, right=None):
            self._element = element
            self._parent = parent
            self._left = left
            self._right = right

    class Position(BinaryTree):

        def __init__(self, container, node):
            self._container = container
            self._node = node

        def element(self):
            return self._node._element

        def __eq__(self, other):
            return type(other) is type(self) and other._node is self._node

    def _validate(self, p):
        if not isinstance(p, self.Position):
            raise TypeError("p must be proper Position type")
        if p._container is not self:
            raise ValueError("p does not belong to this container")
        if p._node._parent is p._node:
            raise ValueError("p is no longer valid")
        return p._node

    def _make_position(self, node):
        return self.Position(self, node) if node is not None else None

    def __init__(self):
        self._root = None
        self._size = 0

    def __len__(self):
        return self._size

    def root(self):
        return self._make_position(self._root)

    def parent(self, p):
        node = self._validate(p)
        return self._make_position(node._parent)

    def left(self, p):
        node = self._validate(p)
        return self._make_position(node._left)

    def right(self, p):
        node = self._validate(p)
        return self._make_position(node._right)

    def num_children(self, p):
        node = self._validate(p)
        count = 0
        if node._left is not None:
            count += 1
        if node._right is not None:
            count += 1
        return count

    def _add_root(self, e):
        if self._root is not None:
            raise ValueError("Root exists")
        self._size += 1
        self._root = self._Node(e)
        return self._make_position(self._root)

    def _add_left(self, p, e):
        node = self._validate(p)
        if node._left is not None:
            raise ValueError("Left child exists.")
        self._size += 1
        node._left = self._Node(e, node)
        return self._make_position(node._left)

    def _add_right(self, p, e):
        node = self._validate(p)
        if node._right is not None:
            raise ValueError("Right child exists")
        self._size += 1
        node._right = self._Node(e, node)
        return self._make_position(node._right)

    def _replace(self, p, e):
        node = self._validate(p)
        old = node._element
        node._element = e
        return old

    def _delete(self, p):
        node = self._validate(p)
        if self.num_children(p) == 2:
            raise ValueError("p has two children")
        child = node._left if node._left else node._right
        if child is not None:
            child._parent = node._parent
        if node is self._root:
            self._root = child
        else:
            parent = node._parent
            if node is parent._left:
                parent._left = child
            else:
                parent._right = child
        self._size -= 1
        node._parent = node
        return node._element

    def _attach(self, p, t1, t2):
        node = self._validate(p)
        if not self.is_leaf(p):
            raise ValueError('position must be leaf')
        if not type(self) is type(t1) is type(t2):
            raise TypeError("Tree types must match")
        self._size += len(t1) + len(t2)
        if not t1.is_empty():
            t1._root._parent = node
            node._left = t1._root
            t1._root = None
            t1._size = 0
        if not t2.is_empty():
            t2._root._parent = node
            node._right = t2._root
            t2._root = None
            t2._size = 0

    def _delete_subtree(self, p):
        linkqueue = LinkQueue()
        linkqueue.enqueue(p)
        while len(linkqueue) != 0:
            node = linkqueue.dequeue()
            print(node.element(), end=' ')
            for children in self.children(node):
                linkqueue.enqueue(children)
            node._node._parent = node._node._left = node._node._right = node._node._element = None

    def _swap(self, e, q):
        # TODO: Please write your code here
        # Time complexity requirement: O(1)
        # Space complexity requirement: O(1)
        a = self._validate(e)
        b = self._validate(q)

        if a is b:
            return

        def replace_parent_child(parent, old_child, new_child):
            if parent is None:
                self._root = new_child
                if new_child is not None:
                    new_child._parent = None
            else:
                if parent._left is old_child:
                    parent._left = new_child
                else:
                    parent._right = new_child
                if new_child is not None:
                    new_child._parent = parent

        def set_children(node, left, right):
            node._left = left
            node._right = right
            if left is not None:
                left._parent = node
            if right is not None:
                right._parent = node

        #orginial nodes
        pa, pb = a._parent, b._parent
        al, ar = a._left, a._right
        bl, br = b._left, b._right

        #a is direct parent of b
        if b._parent is a:
            replace_parent_child(pa, a, b)

            if a._left is b:
                set_children(b, a, ar)
                set_children(a, bl, br)
                b._parent = pa if pa is not None else None
                a._parent = b
            else:
                set_children(b, al, a)
                set_children(a, bl, br)
                b._parent = pa if pa is not None else None
                a._parent = b
            return

        #b is direct parent of a (symmetric)
        if a._parent is b:
            replace_parent_child(pb, b, a)

            if b._left is a:
                set_children(a, b, br)
                set_children(b, al, ar)
                a._parent = pb if pb is not None else None
                b._parent = a
            else:
                set_children(a, al, b)
                set_children(b, al, ar)
                a._parent = pb if pb is not None else None
                b._parent = a
            return

        #individual nodes, but not same parents
        if pa != pb:
            replace_parent_child(pa, a, b)
            replace_parent_child(pb, b, a)
            set_children(a, bl, br)
            set_children(b, al, ar)
            return

        #a,b have same parents
        parent=pa
        if parent._left is a:
            parent._left = b
            parent._right =a
        else:
            parent._left = a
            parent._right = b
        set_children(a, bl, br)
        set_children(b, al, ar)
        return


def main():
    tree = LinkedBinaryTree()
    root = tree._add_root("Providence")
    left = tree._add_left(root, "Chicago")
    right = tree._add_right(root, "Seattle")
    tree._add_left(left, "Baltimore")
    tree._add_right(left, "New York")

    id_root_old = id(tree.root()._node)
    print(id_root_old, tree.root().element())  # should print <memory id> "Providence"
    id_left_old = id(tree.left(tree.root())._node)
    tree._swap(root, left)  # swap root and left node
    id_root_new = id(tree.root()._node)
    id_left_new = id(tree.left(tree.root())._node)

    print(id_root_new, tree.root().element())  # should print <memory id> "Chicago"

    print(id_root_old == id_left_new and id_root_new == id_left_old)  # should print true


if __name__ == '__main__':
    main()

