def find_unique_elements(lst):
    unique_list=[]
    for item in lst:
        if lst.count(item)==1:
            unique_list.append(item)
    return unique_list
N=int(input("enter the number of elements:"))
lst=[]
for i in range(N):
    print("enter element",i+1,":",end="")        
    element=input()
    lst.append(element)
unique_element=find_unique_elements(lst) 
print("unique elements: ",unique_element)   
