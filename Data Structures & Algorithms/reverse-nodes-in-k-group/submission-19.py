# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next


"""
0. lets redo this stupid question yah
- What do they wan ?
- They want to keep revesering every kth group and join back
- Fkin stupid
- Well the intuition is that we hav the??? the wafd?
- We can use the reveser node thingy
- And the get_kth function that reduces the value of k iteratively
- Also note that we need to use some ummy node for this yah
- where I will sever getkth revese and reattach and move up somehting liek that 

        dummy = ListNode(0, head)
        # Note how this pointns yah it is a new node right before
        prev_grp = dummy # So in thee code later you will have to be prev_grp.next something liek that

        while True: # Yah from what I rmb it is while true with a break yah inside, break when there is very liittle number of nodes left to reveser
            
            # So i got 3 pieces. I got to combine them tgt???

            kth = self.get_kth(prev_grp.next, k)

            if kth == None:
                break
            
            # have to sever them 
            next_grp = kth.next
            kth.next = None

            # But I want to keep prev_grp 
            old_head = prev_grp.next

            new_head_reversed = self.reverse(old_head)

            prev_grp.next = new_head_reversed

            old_head.next = next_grp

            prev_grp = old_head

        return dummy.next



        

    def reverse(self, head):
        prev, curr = None, head

        while curr:
            tmp = curr.next
            curr.next = prev
            prev = curr
            curr = tmp

        return prev

    def get_kth(self, head, k):
        # How do this shit, we get kth?? IDK 
        # URMMMMM what do we do?
        curr = head
        # This question want use to keep movingtand ffind the pointer at which we are at the correct node??

        while curr and k>1:
            curr = curr.next
            k -= 1
        
        return curr

26/12
- What do we want, we want to reverse every k 
- So we have to reverse every k node
- i create function reverse and getkth 
- THen we we will hvae sever it propelry!!

"""

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        # How do i do this question???/
        # We got the get the kth node ,and reverse function as well would benice hor 
    
        # okay now what we have to create a dummyi guess
    
        dummy = ListNode(0,head) # Which will point to the next head 

        prev_grp = dummy 

        while True:
            kth_node = self.getkth(prev_grp.next, k) # We will get the 

            if not kth_node:
                break
            
            # Then we have to sever
            next_grp = kth_node.next 

            kth_node.next = None

            # We have to reverse
            reverse_head = prev_grp.next
            new_head = self.reverse(reverse_head)
            # kth_node will be the new start
            reverse_head.next = next_grp
            prev_grp.next = new_head

            prev_grp = reverse_head
     

        
        # Then you have to attach back 
        return dummy.next

        
    def reverse(self, head):
        curr , prev = head, None

        while curr:
            temp = curr.next
            curr.next = prev
            prev = curr
            curr = temp # We have to move 
        
        return prev
        
    def getkth(self, head, k): # we will minus k until we get that node

        curr = head
        
        while curr and k>1: # Then we will contnu e
            curr = curr.next
            k -= 1

        return curr

        # SHoud be like this





