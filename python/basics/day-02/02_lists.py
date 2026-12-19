#list stores multiple values in one variable

#lists are mutable --> we can change the value of characters in lists
""" .append("") #add to end
.insert(1, "")    #insert at a position
.remove("")         #remove the given element 
.pop()                   #remove the last element
.sort()           #sort hte list      
.reverse()        #reverse the list
.len()            #find the length of the list                  """               

marks = [89,56,98,87,96]

for mark in marks:            #looping in lists
    print(mark)

#cannot be able to find the sum 
#but i know we have to find the sum and then do avg = sum / len(marks)


total = sum(marks)                      #sum() is inbuilt function to find the sum
avg = total / len(marks)
print(avg)
marks.sort()                            #sort() is inbuilt function to sort the elements
print("Sorted list = ", marks)
print("Lowest marks = ",marks[0], "; Highsest marks = ",marks[-1])