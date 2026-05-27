class Node:
    def __init__(self, data=None):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None

    def insert_at_end(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            return
        cur = self.head
        while cur.next:
            cur = cur.next
        cur.next = new_node

    def print_list(self):
        cur = self.head
        elements = []
        while cur:
            elements.append(str(cur.data))
            cur = cur.next
        print(" -> ".join(elements) if elements else "Порожній список")

    # 1. Завдання 1: Реверсування однозв'язного списку
    def reverse(self):
        prev = None
        current = self.head
        while current:
            next_node = current.next
            current.next = prev
            prev = current
            current = next_node
        self.head = prev

    # 2. Завдання 1: Алгоритм сортування (Сортування злиттям / Merge Sort)
    def sort(self):
        if self.head is None or self.head.next is None:
            return
        self.head = self._merge_sort(self.head)

    def _merge_sort(self, head):
        if head is None or head.next is None:
            return head

        # Знаходимо середину списку
        middle = self._get_middle(head)
        next_to_middle = middle.next
        middle.next = None

        # Рекурсійно сортуємо обидві половини
        left = self._merge_sort(head)
        right = self._merge_sort(next_to_middle)

        # Зливаємо відсортовані половини
        return self._sorted_merge(left, right)

    def _get_middle(self, head):
        if head is None:
            return head
        slow = head
        fast = head
        while fast.next and fast.next.next:
            slow = slow.next
            fast = fast.next.next
        return slow

    def _sorted_merge(self, a, b):
        result = None
        if a is None:
            return b
        if b is None:
            return a

        if a.data <= b.data:
            result = a
            result.next = self._sorted_merge(a.next, b)
        else:
            result = b
            result.next = self._sorted_merge(a, b.next)
        return result

# 3. Завдання 1: Функція, що об'єднує два відсортовані списки
def merge_sorted_lists(llist1, llist2):
    merged_llist = LinkedList()
    dummy = Node()
    tail = dummy

    p1 = llist1.head
    p2 = llist2.head

    # Зливаємо, змінюючи посилання (без створення нових вузлів)
    while p1 and p2:
        if p1.data <= p2.data:
            tail.next = p1
            p1 = p1.next
        else:
            tail.next = p2
            p2 = p2.next
        tail = tail.next

    if p1:
        tail.next = p1
    if p2:
        tail.next = p2

    merged_llist.head = dummy.next
    
    # Очищуємо оригінальні списки, оскільки їх вузли були забрані в новий список
    llist1.head = None
    llist2.head = None

    return merged_llist

if __name__ == '__main__':
    print("--- 1. Реверсування однозв'язного списку ---")
    ll1 = LinkedList()
    for i in [1, 2, 3, 4, 5]:
        ll1.insert_at_end(i)
    print("Оригінальний список:")
    ll1.print_list()
    ll1.reverse()
    print("Після реверсування:")
    ll1.print_list()

    print("\n--- 2. Сортування списку (Merge Sort) ---")
    ll2 = LinkedList()
    for i in [4, 7, 2, 1, 9, 3, 5]:
        ll2.insert_at_end(i)
    print("Невідсортований список:")
    ll2.print_list()
    ll2.sort()
    print("Відсортований список:")
    ll2.print_list()

    print("\n--- 3. Об'єднання двох відсортованих списків ---")
    list1 = LinkedList()
    for i in [1, 3, 5, 7]:
        list1.insert_at_end(i)
    
    list2 = LinkedList()
    for i in [2, 4, 6, 8, 10]:
        list2.insert_at_end(i)
        
    print("Список 1:")
    list1.print_list()
    print("Список 2:")
    list2.print_list()
    
    merged_list = merge_sorted_lists(list1, list2)
    print("Об'єднаний відсортований список:")
    merged_list.print_list()
