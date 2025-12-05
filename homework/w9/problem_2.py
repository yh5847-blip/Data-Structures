class TwoFourTreeNode:
    def __init__(self):
        self.keys = [None] * 3
        self.children = [None] * 4
        self.parent = None

    def child_index(self, node):
        for idx, child in enumerate(self.children):
            if child is node:
                return idx
        return -1

    def is_leaf(self):
        return all(child is None for child in self.children)

    def __repr__(self):
        return f"<TwoFourTreeNode keys={self.keys}>"

    def _get_root(self):
        node = self
        while node.parent is not None:
            node = node.parent
        return node

    def search(self, key):
        count = 0
        while count < 3 and self.keys[count] is not None:
            count += 1

        for i in range(count):
            if key == self.keys[i]:
                return self, i
            if key < self.keys[i]:
                if self.is_leaf():
                    return None, -1
                return self.children[i].search(key)

        if self.is_leaf():
            return None, -1
        return self.children[count].search(key)

    def delete(self, key):
        # TODO: Please write your code here#
        # Find the node containing the key
        result = self.search(key)

        # Check if result is valid
        if result is None or result[0] is None or result[1] == -1:
            return  self._get_root()

        node, idx = result

        # If key is in internal node, replace with predecessor
        if not node.is_leaf():
            # Find predecessor
            pred_node = node.children[idx]
            while not pred_node.is_leaf():
                i = 0
                while i < 4 and pred_node.children[i] is not None:
                    i += 1
                pred_node = pred_node.children[i - 1]

            pred_idx = 0
            while pred_idx < 3 and pred_node.keys[pred_idx] is not None:
                pred_idx += 1
            pred_idx -= 1

            node.keys[idx] = pred_node.keys[pred_idx]
            node = pred_node
            idx = pred_idx

        node._delete_from_leaf(idx)

        if node is not None:
            node._fix_underflow()

        return self._get_root()

    def _delete_from_leaf(self, idx):
        for i in range(idx, 2): #包含直接删leaf和删predecessor
            self.keys[i] = self.keys[i + 1]
        self.keys[2] = None

    def _fix_underflow(self):
        key_count = 0
        for k in self.keys:
            if k is not None:
                key_count += 1

        if key_count >= 1:
            return

        # Underflow
        if self.parent is None: #删完根节点为空
            if not self.is_leaf(): #不是空叶子节点，也就是说它还有孩子，才需要管
                if self.children[0] is not None:
                    only_child = self.children[0]
                    self.keys = only_child.keys[:] #根只有一个孩子（可能是合并了的两个children），让孩子成为新的根
                    self.children = only_child.children[:]

                    for child in self.children:
                        if child:
                            child.parent = self
            return

        parent = self.parent
        my_idx = parent.child_index(self)

        if my_idx > 0 and parent.children[my_idx - 1]:
            left_sib = parent.children[my_idx - 1]
            left_key_count = sum(1 for k in left_sib.keys if k is not None)

            if left_key_count > 1:
                self._borrow_from_left(my_idx)
                return

        if my_idx < 3 and parent.children[my_idx + 1]:
            right_sib = parent.children[my_idx + 1]
            right_key_count = sum(1 for k in right_sib.keys if k is not None)

            if right_key_count > 1:
                self._borrow_from_right(my_idx)
                return

        if my_idx > 0 and parent.children[my_idx - 1]:
            self._merge_with_left(my_idx)
        elif my_idx < 3 and parent.children[my_idx + 1]:
            self._merge_with_right(my_idx)

    def _borrow_from_left(self, my_idx):
        parent = self.parent
        left_sib = parent.children[my_idx - 1]

        left_key_idx = 0
        while left_key_idx < 3 and left_sib.keys[left_key_idx] is not None:
            left_key_idx += 1
        left_key_idx -= 1

        separator = parent.keys[my_idx - 1]
        self.keys[0] = separator

        parent.keys[my_idx - 1] = left_sib.keys[left_key_idx]
        left_sib.keys[left_key_idx] = None

        if not self.is_leaf():
            self.children[0] = left_sib.children[left_key_idx + 1]
            if self.children[0]:
                self.children[0].parent = self
            left_sib.children[left_key_idx + 1] = None

    def _borrow_from_right(self, my_idx):
        parent = self.parent
        right_sib = parent.children[my_idx + 1]

        separator = parent.keys[my_idx]
        self.keys[0] = separator

        parent.keys[my_idx] = right_sib.keys[0]

        for i in range(2):
            right_sib.keys[i] = right_sib.keys[i + 1]
        right_sib.keys[2] = None


        if not self.is_leaf():
            self.children[1] = right_sib.children[0]
            if self.children[1]:
                self.children[1].parent = self
            for i in range(3):
                right_sib.children[i] = right_sib.children[i + 1]
            right_sib.children[3] = None

    def _merge_with_left(self, my_idx):
        parent = self.parent
        if parent is None:
            return

        left_sib = parent.children[my_idx - 1]
        separator = parent.keys[my_idx - 1]
        left_count = 0
        while left_count < 3 and left_sib.keys[left_count] is not None:
            left_count += 1

        left_sib.keys[left_count] = separator

        if not self.is_leaf() and self.children[0]:
            left_sib.children[left_count + 1] = self.children[0]
            self.children[0].parent = left_sib

        for i in range(my_idx - 1, 2):
            parent.keys[i] = parent.keys[i + 1]
        parent.keys[2] = None

        for i in range(my_idx, 3):
            parent.children[i] = parent.children[i + 1]
        parent.children[3] = None

        if parent is not None:
            parent._fix_underflow()

    def _merge_with_right(self, my_idx):
        parent = self.parent
        if parent is None:
            return

        right_sib = parent.children[my_idx + 1]

        separator = parent.keys[my_idx]

        self.keys[0] = separator

        right_count = 0
        while right_count < 3 and right_sib.keys[right_count] is not None:
            self.keys[1 + right_count] = right_sib.keys[right_count]
            right_count += 1

        if not self.is_leaf():
            for i in range(4):
                if right_sib.children[i] and (1+i)<4:
                    self.children[1 + i] = right_sib.children[i]
                    right_sib.children[i].parent = self

        for i in range(my_idx, 2):
            parent.keys[i] = parent.keys[i + 1]
        parent.keys[2] = None

        for i in range(my_idx + 1, 3):
            parent.children[i] = parent.children[i + 1]
        parent.children[3] = None

        if parent is not None:
            parent._fix_underflow()


def main():
    # --- tests for search ---
    # build tree inline
    root = TwoFourTreeNode()
    nodeA = TwoFourTreeNode()
    nodeB = TwoFourTreeNode()
    leaf0 = TwoFourTreeNode()
    leaf1 = TwoFourTreeNode()
    leaf2 = TwoFourTreeNode()
    leaf3 = TwoFourTreeNode()
    leaf4 = TwoFourTreeNode()

    root.keys = [12, None, None]
    nodeA.keys = [5, 10, None]
    nodeB.keys = [15, None, None]

    leaf0.keys = [3, 4, None]
    leaf1.keys = [6, 7, 8]
    leaf2.keys = [11, None, None]
    leaf3.keys = [13, 14, None]
    leaf4.keys = [17, None, None]

    nodeA.children[0] = leaf0
    nodeA.children[1] = leaf1
    nodeA.children[2] = leaf2
    leaf0.parent = nodeA
    leaf1.parent = nodeA
    leaf2.parent = nodeA

    nodeB.children[0] = leaf3
    nodeB.children[1] = leaf4
    leaf3.parent = nodeB
    leaf4.parent = nodeB

    root.children[0] = nodeA
    root.children[1] = nodeB
    nodeA.parent = root
    nodeB.parent = root

    # tests for found keys
    assert root.search(12) == (root, 0), "12 should be at root[0]"
    assert root.search(5) == (nodeA, 0), "5 should be at nodeA[0]"
    assert root.search(10) == (nodeA, 1), "10 should be at nodeA[1]"
    assert root.search(13) == (leaf3, 0), "13 should be at leaf3[0]"

    # tests for missing keys
    assert root.search(3.2) == (None, -1), "3.2 should not be found"
    assert root.search(20) == (None, -1), "20 should not be found"
    assert root.search(0) == (None, -1), "0 should not be found"
    assert root.search(9) == (None, -1), "9 should not be found"

    print("Search tests passed!")

    # --- tests for delete ---
    # 1. Delete a key from a leaf node
    root = TwoFourTreeNode()
    nodeA = TwoFourTreeNode()
    nodeB = TwoFourTreeNode()
    leaf0 = TwoFourTreeNode()
    leaf1 = TwoFourTreeNode()
    leaf2 = TwoFourTreeNode()
    leaf3 = TwoFourTreeNode()
    leaf4 = TwoFourTreeNode()

    root.keys = [12, None, None]
    nodeA.keys = [5, 10, None]
    nodeB.keys = [15, None, None]

    leaf0.keys = [3, 4, None]
    leaf1.keys = [6, 7, 8]
    leaf2.keys = [11, None, None]
    leaf3.keys = [13, 14, None]
    leaf4.keys = [17, None, None]

    nodeA.children[0] = leaf0
    nodeA.children[1] = leaf1
    nodeA.children[2] = leaf2
    leaf0.parent = nodeA
    leaf1.parent = nodeA
    leaf2.parent = nodeA

    nodeB.children[0] = leaf3
    nodeB.children[1] = leaf4
    leaf3.parent = nodeB
    leaf4.parent = nodeB

    root.children[0] = nodeA
    root.children[1] = nodeB
    nodeA.parent = root
    nodeB.parent = root

    root.delete(4)
    assert root.search(4) == (None, -1), "4 should be deleted from leaf0"

    # 2. Delete a key from an internal node (should replace with predecessor)
    root = TwoFourTreeNode()
    nodeA = TwoFourTreeNode()
    nodeB = TwoFourTreeNode()
    leaf0 = TwoFourTreeNode()
    leaf1 = TwoFourTreeNode()
    leaf2 = TwoFourTreeNode()
    leaf3 = TwoFourTreeNode()
    leaf4 = TwoFourTreeNode()

    root.keys = [12, None, None]
    nodeA.keys = [5, 10, None]
    nodeB.keys = [15, None, None]

    leaf0.keys = [3, 4, None]
    leaf1.keys = [6, 7, 8]
    leaf2.keys = [11, None, None]
    leaf3.keys = [13, 14, None]
    leaf4.keys = [17, None, None]

    nodeA.children[0] = leaf0
    nodeA.children[1] = leaf1
    nodeA.children[2] = leaf2
    leaf0.parent = nodeA
    leaf1.parent = nodeA
    leaf2.parent = nodeA

    nodeB.children[0] = leaf3
    nodeB.children[1] = leaf4
    leaf3.parent = nodeB
    leaf4.parent = nodeB

    root.children[0] = nodeA
    root.children[1] = nodeB
    nodeA.parent = root
    nodeB.parent = root

    root.delete(15)
    assert root.search(15) == (None, -1), "15 should be deleted from nodeB"

    # 3. Delete a key causing a borrow/merge operation
    root = TwoFourTreeNode()
    nodeA = TwoFourTreeNode()
    nodeB = TwoFourTreeNode()
    leaf0 = TwoFourTreeNode()
    leaf1 = TwoFourTreeNode()
    leaf2 = TwoFourTreeNode()
    leaf3 = TwoFourTreeNode()
    leaf4 = TwoFourTreeNode()

    root.keys = [12, None, None]
    nodeA.keys = [5, 10, None]
    nodeB.keys = [15, None, None]

    leaf0.keys = [3, 4, None]
    leaf1.keys = [6, 7, 8]
    leaf2.keys = [11, None, None]
    leaf3.keys = [13, 14, None]
    leaf4.keys = [17, None, None]

    nodeA.children[0] = leaf0
    nodeA.children[1] = leaf1
    nodeA.children[2] = leaf2
    leaf0.parent = nodeA
    leaf1.parent = nodeA
    leaf2.parent = nodeA

    nodeB.children[0] = leaf3
    nodeB.children[1] = leaf4
    leaf3.parent = nodeB
    leaf4.parent = nodeB

    root.children[0] = nodeA
    root.children[1] = nodeB
    nodeA.parent = root
    nodeB.parent = root

    root.delete(6)
    assert root.search(6) == (None, -1), "6 should be deleted causing rebalancing"

    # 4. Delete the root key, causing tree height to decrease
    root = TwoFourTreeNode()
    nodeA = TwoFourTreeNode()
    nodeB = TwoFourTreeNode()
    leaf0 = TwoFourTreeNode()
    leaf1 = TwoFourTreeNode()
    leaf2 = TwoFourTreeNode()
    leaf3 = TwoFourTreeNode()
    leaf4 = TwoFourTreeNode()

    root.keys = [12, None, None]
    nodeA.keys = [5, 10, None]
    nodeB.keys = [15, None, None]

    leaf0.keys = [3, 4, None]
    leaf1.keys = [6, 7, 8]
    leaf2.keys = [11, None, None]
    leaf3.keys = [13, 14, None]
    leaf4.keys = [17, None, None]

    nodeA.children[0] = leaf0
    nodeA.children[1] = leaf1
    nodeA.children[2] = leaf2
    leaf0.parent = nodeA
    leaf1.parent = nodeA
    leaf2.parent = nodeA

    nodeB.children[0] = leaf3
    nodeB.children[1] = leaf4
    leaf3.parent = nodeB
    leaf4.parent = nodeB

    root.children[0] = nodeA
    root.children[1] = nodeB
    nodeA.parent = root
    nodeB.parent = root

    root.delete(12)
    assert root.search(12) == (None, -1), "12 should be deleted and tree height adjusted"

    print("Delete tests passed!")

if __name__ == "__main__":
    main()
