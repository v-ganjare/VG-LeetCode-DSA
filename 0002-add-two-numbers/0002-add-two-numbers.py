# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def addTwoNumbers(self, l1, l2):
        ans=ListNode(0)
        temp=ans
        carry=0
        while l1 or l2 or carry:
            a=l1.val if l1 else 0
            b=l2.val if l2 else 0
            sum=a+b+carry
            digit=sum%10
            carry=sum//10
            temp.next=ListNode(digit)
            temp=temp.next

            if l1:
                l1=l1.next
            if l2:
                l2=l2.next

        return ans.next

