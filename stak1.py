class STACk :
    
    def __init__ (self , maxSize):
        self.stk = []
        self.maxSize = maxSize
        
    def IsFull(self):
        if len(self.stk) == self.maxSize:
            return True
        else:
            return False 
    
    def IsEmpty(self):
        if len(self.stk) == 0 :
            return True 
        else :
            return False
    
    def push(self,val):
        if self.IsFull():
            print("Stack is full")
        else :
            self.stk.append(val)
        
        
    def display(self):
        if self.IsEmpty():
            print("Stack is empty ")
        else :
            for i in range (len(self.stk)-1,-1,-1):
                print(self.stk[i])
            
    def pop(self):
        if self.IsEmpty():
            print("Stack has no element")
        else:
            self.stk.pop()    
            
            
    
    def peek(self):
        if self.IsEmpty():
            print("Stack has no element to peek")
        else :
            print("Top elemnt in stack :-", self.stk[-1])
            
        
s1 = STACk(5)
s1.push(5)
s1.push(4)
s1.push(3)
s1.push(2)
s1.push(1)
s1.push(6)
s1.pop()
s1.peek()
s1.display()  
'''

----------------------------------------------------------------------------------------------------------------------------   

STACk

1: Stack is a linear dynamic Datastrusture works with the principle of last in first out (LIFO) or first in Last out manner .
2: In python DSA we need to create stack with the help of list , with or without limited size .
3: In this we can handle both homogenous and heterogenous elemnts including duplicates . 
4: Insertion and deletion of elements is happening at top end . 

ex: class Stack:
        def __init__(self):
            self.stk = []

----------------------------------------------------------------------------------------------------------------------------
            
STACK OPERATIONS 

Push()    : to add element from top
Pop()     : to remove element from top 
Peek()    : to display top element 
Display() : display all element in stack 
IsFull()  : returns true if stack reached maxSize or reaches false
IsEmpty() : returns true if stack contains zero elements 

----------------------------------------------------------------------------------------------------------------------------

ADVANTAGES 

1: Easy to emplement , easy to perform insert and delete with O(1) complexity .
2: Used to manage each function call in resursion . 
3: Used in backtracking algorithm to manage the each iterative traversing .
4: Suppoprts in evaluating the expressions like infix and postfix  . 

----------------------------------------------------------------------------------------------------------------------------

DISADVANTAGES 

1: In this has a access to use only the top mmost element and there is no direct acces of middle elements . 
2: In this search operation as the complexity of O(n) .
3: Fixing the stack size may leads to stack over flow .

----------------------------------------------------------------------------------------------------------------------------

REAL TIME EXAMPLES 

1:  Handling the browing history in search engine .
2: Used in undo operations in text editor .
3: Used to perform DFS traversing in graphs . 
4: Used to evaluate balanced paranthesis .  [[[({})]]]

-----------------------------------------------------------------------------------------------------------------
            
'''