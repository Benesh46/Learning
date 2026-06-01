from dataclasses import dataclass

@dataclass
class Node:
    left:"Node"
    right:"Node"
    value:int

head = Node(
    value = 8, 
    left = Node(
        value = 6, 
        left = Node(
            value = 4, 
            left = None, 
            right = Node(
                value = 2, 
                left = None, 
                right = None
                )
            ), 
        right = None
        ),
    right = Node(
        value = 1, 
        left = Node(
            value = 3, 
            left = None, 
            right = None
            ), 
        right = Node(
            value = 5, 
            left = Node(
                value = 7 , 
                left = None, 
                right =Node(value = -1, left = None, right = None) 
                ), 
            right = None
            )
        )
)

def backtracking(head, path = ""):
    if head is None:
        return None
    path += str(head.value) + " "

    if head.value == -1:
        return path
    left_result = backtracking(head.left, path)
    if left_result is not None:
        return left_result

    right_result = backtracking(head.right, path)
    if right_result is not None:
        return right_result

    return None        

print(backtracking(head))