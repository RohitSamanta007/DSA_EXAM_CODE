
class BST:

    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None
    
    def insert(self, data):
        if self.data == data:
            return
        
        if data < self.data:
            if self.left is None:
                self.left = BST(data)
            else:
                self.left.insert(data)
        else:
            if self.right is None:
                self.right = BST(data)
            else:
                self.right.insert(data)
    
    def search(self, val):
        # if value if found
        if self.data == val:
            return True
        
        # if target value is less than the current node value -> go to left subtree
        if val < self.data:
            if self.left:
                return self.left.search(val)
            else:
                return False
        
        # else targer value is greater than the current node value -> go to right subtree
        else:
            if self.right:
                return self.right.search(val)
            else:
                return False
        
    
    def preorderTraversal(self, root):
        if root is None:
            return
        print(root.data, end=" ")
        self.preorderTraversal(root.left)
        self.preorderTraversal(root.right)

    def inorderTraversal(self, root):
        ls = []
        if root:
            ls = self.inorderTraversal(root.left)
            ls.append(root.data)
            ls = ls + self.inorderTraversal(root.right)
        return ls

    def postorderTraversal(self, root):
        if root is None:
            return
        self.postorderTraversal(root.left)
        self.postorderTraversal(root.right)
        print(root.data, end=" ")

    def count_nodes(self, root):
        if root is None:
            return 0
        else:
            return self.count_nodes(root.left) + self.count_nodes(root.right) + 1
    
    def count_leaf_nodes(self, root):
        if root is None:
            return 0
        elif root.left is None and root.right is None:
            return 1
        else:
            return self.count_leaf_nodes(root.left) + self.count_leaf_nodes(root.right)

    def count_nonleaf_node(self, root):
        if root is None:
            return 0
        elif root.left is None and root.right is None:
            return 0
        else:
            return self.count_nonleaf_node(root.left) + self.count_nonleaf_node(root.right) + 1
    
    def largest_node(self, root):
        if root is None or root.right is None:
            return root.data
        else:
            return self.largest_node(root.right)

    def samllest_node(self, root):
        if root is None or root.left is None:
            return root.data
        else:
            return self.samllest_node(root.left)
    
    def get_min_node(self):
        if self.left is None:
            return self.data
        return self.left.get_min_node()

    def delete(self, key):
        if key < self.data:
            if self.left:
                self.left = self.left.delete(key)
        elif key > self.data:
            if self.right:
                self.right = self.right.delete(key)
        else:
            if self.left is None and self.right is None:
                return None
            elif self.left is None:
                return self.right
            elif self.right is None:
                return self.left
        
            # min_value = self.right.samllest_node(self.right) 
            min_value = self.right.get_min_node()
            self.data = min_value
            self.right = self.right.delete(min_value)
        
        return self



if __name__ == "__main__":
    root = BST(45)
    root.insert(63)
    root.insert(19)
    root.insert(23)
    root.insert(75)
    root.insert(80)
    root.insert(27)
    root.insert(9)
    root.insert(52)

    print("Preorder traversal of BST : ", end="")
    root.preorderTraversal(root)
    print()

    print("Inorder traversal of BST : ", end="")
    result = root.inorderTraversal(root)
    print(result)

    print("Postorder traversal of BST : ", end="")
    root.postorderTraversal(root)
    print()

    root = root.delete(45)
    print("Inorder traversal of BST : ", end="")
    result = root.inorderTraversal(root)
    print(result)

    print("The total number of nodes is : ", root.count_nodes(root))
    print("The total number of leaf nodes is : ", root.count_leaf_nodes(root))
    print("The total number of non-leaf nodes is : ", root.count_nonleaf_node(root))
    print("The largest node in the BST is : ", root.largest_node(root))
    print("The mininum node in the BST is : ", root.get_min_node())

    print("Searcing in BST : ", root.search(63))
    print("Searcing in BST : ", root.search(100))
    