List = [1,2,3,4,5] #list is immutable(we can change the order for list and it have index from (0,n))

print(type(List))

#nested list

a = [[1,2,3],[2,3,4]] #-- list inside list

#range

print(list(range(5))) #[0, 1, 2, 3, 4]

print(range(5)) #(0,5)

#List slicing [first index : last index+1]
#[0,1,2,3,4,5,...................n] -- a[0] = 0
#negative index [-n,.......,-3,-2,-1]
a = [1,2,3,4,5,6]

print(a[1:3])

#list[first:end+1:step] (step is to skip the index)

print(a[0:6:2]) #here it will skip one number and print the second number (1,3,5)

print(a[-6:-1:2])

#when we want print the list from backward we need you [start:end-1:-1]
#always step go's from left to right , To reverse the step give -1 so it will go from right to left

print(a[-1:-3:-1]) #[6, 5]

list = [10,20,30,40,50,60,70]

#print 4th and 6th element from starting
#print alternate numbers from end (right to left)

print(list[-4:-7:-2])

print(list[-1::-2])

print(list[0:3])

print(list[2:4])
