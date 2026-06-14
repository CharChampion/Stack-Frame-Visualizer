print("STACK FRAME VISUALIZER")

def linear_recursion(n):
    if n == 0:
        return 0
    print(n)
    linear_recursion(n - 1)
linear_recursion(5)

print("==========================================================================================")

def tail_recursion(n):
    if n == 0:
        return 0
    print(n)
    tail_recursion(n - 1)
tail_recursion(5)

print("==========================================================================================")


def head_recursion(n, num):
    if n > num:
        return 0
    head_recursion(n + 1, num)
    print(n)
head_recursion(1, 5)

print("==========================================================================================")


def increasing_decreasing(n):
    if n == 0:
        return 0
    print(n)
    increasing_decreasing(n - 1)
    print(n)
increasing_decreasing(5)

print("==========================================================================================")


def tree_recursion(n):
    if n == 0:
        return 0
    print(n)
    tree_recursion(n - 1)
    tree_recursion(n - 1)

print("==========================================================================================")


print("Linear Recursion displays one recursive call at each level.")
print("Tail Recursion displays the recursive call happening after the printing.")
print("Head Recursion displays the recursive call happening before the printing.")
print("The Increasing-Decreasing Recursion displays the recursive call hapenning before and after the printing.")
print("The Tree Recursion displays the recursive call happening more than once at each level.")