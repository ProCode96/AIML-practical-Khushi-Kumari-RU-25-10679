"""Exp 3: Append, reverse, membership and length."""
def append_lists(a, b): return a + b
def reverse_list(items): return items[::-1]
def member(item, items): return item in items
if __name__ == "__main__":
    x, y = [1, 2, 3], [4, 5]
    print("Append:", append_lists(x, y))
    print("Reverse:", reverse_list(x))
    print("3 is member:", member(3, x))
    print("Length:", len(x))
