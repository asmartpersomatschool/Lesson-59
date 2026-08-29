#A Python program that introduces the head-tail pattern in lists, showing how the first element becomes the head, the remaining elements become the tail, and an empty list acts as the base case.
def explore_head_tail(lst):
    if not lst:
        print("Base case: The list is empty.")
        return
    
    head = lst[0]
    tail = lst[1:]
    
    print(f"Head: {head}")
    print(f"Tail: {tail}")
    explore_head_tail(tail)

my_list = [1, 2, 3]
explore_head_tail(my_list)
#A Python program that adds all values in a list using recursion by adding the head to the sum of the tail until the list becomes empty.
def recursive_sum(lst):
    if not lst:
        return 0
    
    head = lst[0]
    tail = lst[1:]
    
    return head + recursive_sum(tail)

numbers = [5, 2, 9, 1]
total = recursive_sum(numbers)
print(f"Sum: {total}")
#A Python program that finds the largest value in a list using recursion by comparing the head with the maximum value found in the tail.
def recursive_max(lst):
    if not lst:
        raise ValueError("List is empty")
    if len(lst) == 1:
        return lst[0]
    
    head = lst[0]
    tail_max = recursive_max(lst[1:])

    return head if head > tail_max else tail_max
numbers = [4, 12, 7, 3, 9]
biggest = recursive_max(numbers)
print(f"Largest value: {biggest}")