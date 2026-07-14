class TreeNode:
    def __init__(self, data):
        self.data = data
        self.children = []
        self.parent = None
    
    def add_child(self, child):
        child.parent = self
        self.children.append(child)

    def get_level(self):
        lavel = 0
        p = self.parent
        while p:
            lavel += 1
            p = p.parent 

        return lavel

    def print_tree(self):
        spaces = " " * self.get_level() * 2
        prefix = spaces + "|____" if self.parent else ""
        print(prefix + self.data)
        if self.children:
            for child in self.children:
                child.print_tree()
            print()


def build_product_tree():
    root = TreeNode("Electronics")

    laptop = TreeNode("Laptop")
    laptop.add_child(TreeNode("Mac"))
    laptop.add_child(TreeNode("Surface"))
    laptop.add_child(TreeNode("Thinkpad"))

    cell_Phone = TreeNode("Cell_Phone")
    cell_Phone.add_child(TreeNode("iphone"))
    cell_Phone.add_child(TreeNode("vivo"))
    cell_Phone.add_child(TreeNode("Google Pixel"))

    tv = TreeNode("TV")
    tv.add_child(TreeNode("LG"))
    tv.add_child(TreeNode("Samsung"))
    tv.add_child(TreeNode("Sony"))

    root.add_child(laptop)
    root.add_child(cell_Phone)
    root.add_child(tv)

    return root

if __name__ == "__main__":
    root = build_product_tree()
    root.print_tree()
    print("The level of the root is : ",root.get_level())