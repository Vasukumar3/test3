#syntax
# lambda arguments: expression


# def add(num_1,num_2):#function body
#     return num_1 + num_2
# obj = add(10,5)#function calling,here 10,5 are the actual arguments
# print(obj)


# result = lambda num_1,num_2,a,b,c,d: num_1+num_2+a+b+c+d
# print(result(10,5,10,2,2,4))

# Syntax:
# filter(function, iterable)

# list_1 = [23,4,5,67,2,35,84,1,2,3,4,5,6,7,8,9,10,45,18,24,89,50,4]
# empty_list = []
# for i in list_1:
#     if i%2==0:
#         empty_list.append(i)
# print(empty_list)


# list_1 = [23,4,5,67,2,35,84,1,2,3,4,5,6,7,8,9,10,45,18,24,89,50,4]
# def even(a):
#     return a%2==0
# obj = even(24)
# print(obj)


# list_1 = [23,4,5,67,2,35,84,1,2,3,4,5,6,7,8,9,10,45,18,24,89,50,4]
# def even(a):
#     return a%2==0
# # filter(function,iterable)
# result = filter(even,list_1)
# print(list(result))

# list_1 = [23,4,5,67,2,35,84,1,2,3,4,5,6,7,8,9,10,45,18,24,89,50,4]
# result = filter(lambda a:a%2==0,list_1)
# print(list(result))



	# Syntax:
	# map(function, iterable, ...)
# list_1 = [23,4,5,67,2,35,84,1,2,3,4,5,6,7,8,9,10,45,18,24,89,50,4]
# empty_list = []
# for i in list_1:
#     result = i**2
#     empty_list.append(result)
# print(empty_list)

# def squares(a):
#     return a**2
# obj = squares(4)
# print(obj)


# list_1 = [23,4,5,67,2,35,84,1,2,3,4,5,6,7,8,9,10,45,18,24,89,50,4]
# def squares(a):
#     return a**2
# result = map(squares,list_1)
# print(list(result))


# list_1 = [4,5,67,2,35,84,1,2,3,4,5,6,7,8,9,10,45,18,24,89,50,4]
# list_2 = [4,5,67,2,35,84,1,2,3,4,5,6,7,8,9,10,45,18,24,89,50,4]
# result = map(lambda a,b:a**b,list_1,list_2)
# print(list(result))



# Syntax:
# from functools import reduce
# reduce(function, iterable[, initializer])#initializer--optional

# def add(a,b,c,d):
#     return a+b+c+d
# obj = add(10,20,30,40)
# print(obj)



# from functools import reduce
# list_1 = [4,5,67,2,35,84,1,2,3,4,5,6,7,8,9,10,45,18,24,89,50,4]
# def add(a,b):
#     return a+b
# result = reduce(add,list_1)
# print(result)

# list_1 = [1,2,3,4,5]
# result = reduce(lambda a,b:a+b,list_1)
# print(result)


# """
# generator function --  a genetor -function is defined like a normal function
# but whenever its need to generate a value it does so with the yeild keyword rather than return if body contain yield , the function  automatically becomes a generator function.
# """

# def sample():
#     yield 1#pause or hold
#     yield 2#pause or hold
#     yield 3#pause or hold
# obj = sample()
# print(obj.__next__())
# print(obj.__next__())
# print(obj.__next__())


# work in progress