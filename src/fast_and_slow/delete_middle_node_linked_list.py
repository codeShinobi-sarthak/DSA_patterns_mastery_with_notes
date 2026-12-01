#! Link : https://leetcode.com/problems/delete-the-middle-node-of-a-linked-list/

# Run from the src folder:  python3 -m fast_and_slow.delete_middle_node_linked_list

from fast_and_slow.list_node import ListNode


def delete_middle(head: ListNode) -> ListNode:
    slow = head
    fast = head
    prev = None

    while fast is not None and fast.next is not None:
        prev = slow
        slow = slow.next
        fast = fast.next.next

    prev.next = slow.next
    return head


def print_list(head: ListNode | None) -> None:
    temp = head
    while temp is not None:
        print(temp.val, end=" -> ")
        temp = temp.next
    print("None")


if __name__ == "__main__":
    head = ListNode(1)
    head.next = ListNode(2)
    head.next.next = ListNode(3)
    head.next.next.next = ListNode(4)
    head.next.next.next.next = ListNode(5)

    print("Original List:")
    print_list(head)

    head = delete_middle(head)

    print("After Deleting Middle Node:")
    print_list(head)
