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

    def _get_root(self):
        node = self
        while node.parent is not None:
            node = node.parent
        return node

    def insert(self, key):
        # TODO: Please write your code here
        #empty tree
        if self.keys[0] is None:
            self.keys[0] = key
            return self

        #find_leaf
        current = self
        while not current.is_leaf():
            i = 0
            while i<3 and current.keys[i] is not None and key>current.keys[i]:
                i+=1
            current = current.children[i]

        #check for duplicate
        for k in current.keys:
            if k == key:
                return current._get_root()

        #try to insert
        keys_list = [k for k in current.keys if k is not None]
        keys_list.append(key)
        keys_list.sort()

        #<=3
        if len(keys_list)<=3:
            for i in range(len(keys_list)):
                current.keys[i] = keys_list[i]
            for i in range(len(keys_list),3):
                current.keys[i] = None
            return current._get_root()

        #=4,need to split
        current._split_with_keys(keys_list)
        return current._get_root()

    def _split_with_keys(self,four_keys):
        mid = four_keys[2]
        self.keys[0] = four_keys[0]
        self.keys[1] = four_keys[1]
        self.keys[2] = None
        right = TwoFourTreeNode()
        right.keys[0] = four_keys[3]

        if self.parent is None:
            new_root = TwoFourTreeNode()
            new_root.keys[0] = mid
            new_root.children[0] = self
            new_root.children[1] = right
            self.parent = new_root
            right.parent = new_root

        else:

            parent = self.parent
            self_idx = parent.child_index(self)
            parent_list = [k for k in parent.keys if k is not None]
            parent_list.append(mid)
            parent_list.sort()
            #<=3
            if len(parent_list)<=3:
                for i in range(len(parent_list)):
                    parent.keys[i] = parent_list[i]
                for i in range(len(parent_list),3):
                    parent.keys[i] = None

                j=3

                while j> self_idx+1:
                    parent.children[j] = parent.children[j-1]
                    j -= 1
                parent.children[self_idx+1]=right
                right.parent=parent

            else:
                #overflow
                children_list = []
                for i in range(4):
                    if parent.children[i] == self:
                        children_list.append(self)
                        children_list.append(right)
                        right.parent = parent
                    elif parent.children[i] is not None:
                        children_list.append(parent.children[i])
                parent._split_with_keys_and_children(parent_list,children_list)

    def _split_with_keys_and_children(self,four_keys,five_children):
        mid = four_keys[2]
        self.keys[0] = four_keys[0]
        self.keys[1] = four_keys[1]
        self.keys[2] = None
        self.children[0] = five_children[0]
        self.children[1] = five_children[1]
        self.children[2] = five_children[2]
        self.children[3] = None

        for i in range(3):
            self.children[i].parent = self

        right = TwoFourTreeNode()
        right.keys[0] = four_keys[3]
        right.children[0] = five_children[3]
        right.children[1] = five_children[4]

        for i in range(2):
            right.children[i].parent = right

        if self.parent is None:
            new_root = TwoFourTreeNode()
            new_root.keys[0] = mid
            new_root.children[0] = self
            new_root.children[1] = right
            self.parent = new_root
            right.parent = new_root

        else:

            parent = self.parent
            self_idx = parent.child_index(self)
            parent_list = [k for k in parent.keys if k is not None]
            parent_list.append(mid)
            parent_list.sort()
            # <=3
            if len(parent_list) <= 3:
                for i in range(len(parent_list)):
                    parent.keys[i] = parent_list[i]
                for i in range(len(parent_list), 3):
                    parent.keys[i] = None

                j = 3

                while j > self_idx + 1:
                    parent.children[j] = parent.children[j - 1]
                    j -= 1
                parent.children[self_idx + 1] = right
                right.parent = parent
                return parent._get_root()
            else:
                # overflow
                children_list = []
                for i in range(4):
                    if parent.children[i] == self:
                        children_list.append(self)
                        children_list.append(right)
                        right.parent = parent
                    elif parent.children[i] is not None:
                        children_list.append(parent.children[i])
                parent._split_with_keys_and_children(parent_list, children_list)


def main():
    keys = [12, 5, 10, 15, 3, 4, 6, 7, 8, 11, 13, 14, 17]
    root = TwoFourTreeNode()
    for k in keys:
        root = root.insert(k)

    # --- tests for found keys ---
    assert root.search(12) == (root, 0), "12 should be at root[0]"
    assert root.search(5)[0].keys[0] == 5, "5 should be in left child"
    assert root.search(11)[0].keys[1] == 11, "11 should be in left child"
    assert root.search(13)[0].keys[0] == 13, "13 should be in middle/right leaf"

    # --- tests for missing keys ---
    assert root.search(3.2) == (None, -1), "3.2 should not be found"
    assert root.search(20) == (None, -1), "20 should not be found"
    assert root.search(0) == (None, -1), "0 should not be found"
    assert root.search(9) == (None, -1), "9 should not be found"

    print("All tests passed!")


if __name__ == "__main__":
    main()
