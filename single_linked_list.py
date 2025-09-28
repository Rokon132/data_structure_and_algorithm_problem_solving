class Node :
    def __init__(self,data) :
        self.data = data
        self.next = None

class single_linked_list :
    def __init__(self) :
        self.size = 0
        self.root = None   
    def insert_at_the_begining(self,value) :
        if self.root == None :
            self.root = Node(value)
            self.size += 1
        else :
            temp_node = self.root 
            self.root = Node(value)
            self.root.next = temp_node
            self.size += 1
            
    def insert_at_the_end(self,value) : 
        temp_node = self.root
        if temp_node == None :
            temp_node = Node(value)
            self.root = temp_node
            self.size += 1
        else :
            while(temp_node.next != None) :
                temp_node = temp_node.next
            temp_node.next = Node(value)
            self.size += 1


    def insert_at_fixed_position(self,index,value) :
        if index > size :
            print("out of bound error ")
        else :
            if index == 0 :
                self.insert_at_begining(value)
                return
            temp_node = self.root
            new_node = Node(value)
            it = 1 ;
            while it + 1 < index :
                if temp_node is None :
                    return
                temp_node = temp_node.next
                it += 1
            new_node.next = temp_node.next
            temp_node.next = new_node 
            
    def delete_value(self,key) : 
        temp_node = self.root 
        previous_node = None
        while temp_node != None :
            if key == temp_node.data :
                #delete it 
                if previous_node is None :
                    self.root = self.root.next
                     
                else :
                    previous_node.next = temp_node.next
                return
            previous_node = temp_node
            temp_node = temp_node.next
        
    def search_value(self,key) :
        temp_node = self.root
        idx = 1 
        while temp_node != None :
            if temp_node.data == key :
                return idx ;
            temp_node = temp_node.next
            idx += 1
        return -1   
    def print_single_linked_list(self) : 
        temp_node = self.root 
        while(temp_node != None) :
            print(temp_node.data)
            temp_node = temp_node.next
    
    def reverse_linked_list(self) :
        list1  = single_linked_list()
        temp_node = self.root
        while(temp_node != None) : 
            list1.insert_at_the_begining(temp_node.data)
            temp_node = temp_node.next
        
        return list1
        
        
        
        
        
        
        
        
        

node = Node(30)
list1 = single_linked_list()
list1.root = node 
print(list1.root.data)

list1.root.next = Node(32)
print(list1.root.data , " , " , list1.root.next.data) 


list2 = single_linked_list()
list2.insert_at_the_begining(1)
list2.insert_at_the_begining(2)
list2.insert_at_the_begining(3)
list2.insert_at_the_begining(4)
list2.insert_at_the_begining(5)
list2.insert_at_the_begining(6)
list2.print_single_linked_list()



list3 = single_linked_list()
list3.insert_at_the_end(1)
list3.insert_at_the_end(2)
list3.insert_at_the_end(3)
list3.insert_at_the_end(4)
list3.insert_at_the_end(5)
list3.insert_at_the_end(6)
list3.print_single_linked_list()
list3.delete_value(3)
print("after deletation")
list3.print_single_linked_list()

list3.delete_value(1)
print("after deletation")
list3.print_single_linked_list()



list3.delete_value(6)
print("after deletation")
list3.print_single_linked_list()


list4 = list3.reverse_linked_list()
print("after reverse list3 ")
list4.print_single_linked_list()



print("search value 5  at index ",list3.search_value(5))
