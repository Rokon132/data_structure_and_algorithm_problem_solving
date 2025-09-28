class ListNode :
    def __init__(self,val) :
        self.data = val
        self.next = None

class LinkedList :
    def __init__(self) :
        self.head = None
        self.size = 0
    def insert_left(self,val) :
        node = ListNode(val)
        if self.head == None :
            self.head = node 
            
        else :
            node.next = self.head
            self.head = node
        self.size += 1
    def insert_right(self,val) :
        node = ListNode(val)
        if self.head == None :
            self.head = node 
        else : 
            curr_node = self.head
            while curr_node.next :
                curr_node = curr_node.next
            curr_node.next = node
        self.size += 1
    
    def insert_at_fixed_index(self,idx,val) :
        ct = 0
        node = ListNode(val)
        curr_node = self.head
        if idx  >= self.size :
            return
        if idx == 0 :
            self.insert_left(val)
            return 
        #elif idx == self.size - 1 :
         #   self.insert_right(val)
          #  return
        while ct < idx - 1 : 
            ct += 1
            curr_node = curr_node.next
        if curr_node.next == None :
            curr_node.next = node 
        else :
            node.next = curr_node.next
            curr_node.next = node
        self.size += 1
        return
    def print_linked_list(self) :
        node = self.head
        while node :
            print(node.data)
            node = node.next


    def reverse_linked_list(self) :
        previous = None
        curr_node = self.head
        l1 = LinkedList()
        while curr_node :
            nxt = curr_node.next
            curr_node.next = previous
            previous , curr_node = curr_node , nxt
        self.head = previous
        l1.head = self.head
        l1.size = self.size
        return l1
    

def has_cycle(head) :
    slow , fast = head , head
    while fast and fast.next :
        slow = slow.next 
        fast = fast.next.next
        if fast == slow :
            return true 
    return False

'''
merge two sorted list .

'''
def merge_two_sorted_list(l1,l2) :
    l3 = LinkedList()
    l1_node , l2_node = l1.head , l2.head
    while l1_node and l2_node :
        if l1_node.data <= l2_node.data :
            l3.insert_left(l1_node.data)
            l1_node = l1_node.next
        else :
            l3.insert_left(l2_node.data)
            l2_node = l2_node.next
        l3.size += 1
    while l1_node :
        l3.insert_left(l1_node.data)
        l1_node = l1_node.next
        l3.size += 1
    while l2_node :
        l3.insert_left(l2_node.data) 
        l2_node = l2_node.next
        l3.size += 1
    return l3.reverse_linked_list()



def get_size(head) :
    node = head
    ct = 0
    while node :
        ct += 1
        node = node.next
    return ct
# remove nth node from end :
# 1,2,3,4,5,6,7,8,9
def remove_nth_from_end(head,n) :
    size = get_size(head)
    d = size - n
    ct = 1
    node = head
    while ct < d and node :
        node = node.next
        ct += 1 
    if node.next.next :
        node.next = node.next.next
    else :
        node.next = None 
    
    
    
    
def get_intersection_node(headA , headB) :
    if not headA or not headB :
        return None
    a , b = headA , headB
    while a != b :
        a = a.next if a else headB
        b = b.next if b else headA
    return a

def merge_k_sorted_list(lists) :
    l1 = lists[0]
    l2 = None 
    for i in range(1,len(lists)) :
        l2 = lists[i]
        l1 = merge_two_sorted_list(l1,l2)
    return l1

def copy_linked_list(l1) :
    l2 = LinkedList()
    node = l1.head
    while node :
        l2.insert_left(node.data)
        node = node.next
    l2 = l2.reverse_linked_list()
    return l2
    
# check if a linked list is a palindrome . 
def is_palindrom(l1) :
    node = l1.head
    l2 = LinkedList()
    l2 = copy_linked_list(l1)
    l2 = l2.reverse_linked_list()
    l1_node , l2_node = l1.head , l2.head
    while l1_node and l2_node :
        if l1_node.data != l2_node.data :
            return False
        l1_node , l2_node = l1_node.next , l2_node.next
    if not l1_node and not l2_node :
        return True
    else :
        return False 

# implementation a function to partition a linked list around a value x ( all node < x before nodes >= x)
def list_partition(list1,k) :
    l1 = LinkedList()
    l2 = LinkedList()
    node = list1.head
    while node :
        if node.data < k :
            l1.insert_left(node.data)
        else :
            l2.insert_left(node.data)
        node = node.next
    l1 = l1.reverse_linked_list()
    l2 = l2.reverse_linked_list()
    return l1,l2
    
#return a linked list after k times rotatioin
'''
1,2,3,4,5,6
idx + k      % n == new_idx_after_k_times_rotation 
'''
'''
def get_list_after_k_times_rotation(l1,k)
    l1_index_after_rotation = LinkedList()
    
    idx = 0
    node = l1.head
    while node :
        new_idx = idx + k % l1.size
        l1_index_after_rotation.insert_left(new_idx)
        node = node.next
    l1_index_after_rotatioin = l1_index_after_rotation.reverse_linked_list()
  
   ''' 

list1 = LinkedList()
list1.insert_left(1)
list1.insert_left(2)
list1.insert_left(3)
list1.insert_left(2)
list1.insert_left(1)
#list1.print_linked_list()
print("*******************")
list2 = LinkedList()
list2.insert_left(1)
list2.insert_left(2)
list2.insert_left(3)
list2.insert_left(4)
list2.insert_left(5)
#list1 = list1.reverse_linked_list()
#list2 = list2.reverse_linked_list()
#list1.print_linked_list()
#list2.print_linked_list()
'''
list2.insert_right(5)
list2.insert_at_fixed_index(2,3001)
list2.insert_at_fixed_index(0,3333)
list2.insert_at_fixed_index(6,9999)
list2.print_linked_list()
list2.reverse_linked_list()

print("after reverse")
list2.print_linked_list()

'''
'''
l3 = LinkedList()
l3 = merge_two_sorted_list(list1,list2)
l3.print_linked_list()

remove_nth_from_end(l3.head,4)
print("***********")
l3.print_linked_list()
'''
'''
print(is_palindrom(list1))


list2 = list2.reverse_linked_list()
l1,l2 = list_partition(list2,3)
l1.print_linked_list()
print("partion")
l2.print_linked_list()


'''



