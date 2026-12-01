#! Link : https://leetcode.com/problems/reorder-list/

from fast_and_slow.list_node import ListNode


def reorder_list(head: ListNode) -> None:
    slow = head
    fast = head
    prev = None

    while fast is not None and fast.next is not None:
        prev = slow
        slow = slow.next
        fast = fast.next.next

    prev.next = None
    list1 = head
    list2 = _reverse_list(slow)

    # ! one way
    # while list2 is not None:
    #     next_node = list1.next
    #     list1.next = list2
    #     list1 = list2
    #     list2 = next_node

    while list1 is not None:
        n1 = list1.next
        n2 = list2.next

        list1.next = list2

        if n1 is None:
            break

        list2.next = n1
        list1 = n1
        list2 = n2


def _reverse_list(head: ListNode | None) -> ListNode | None:
    prev = None

    while head is not None:
        next_node = head.next
        head.next = prev
        prev = head
        head = next_node
    return prev


if __name__ == "__main__":
    pass
