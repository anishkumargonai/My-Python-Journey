name = "Anish"
char = "Computer"
print(name[0:3])

print(name[-4:-1]) # This is called negative slicing 

print(name[1 : 4]) # eta r ager ta same karon eta ke same corresponding value diye convert korlam

print(name[ : ]) # [ ] er vetore 1st e kichu lekha nai mane seta 0 lekha 
# last e kichu lekha na thakle seta -1 lekha so etar ans puro Anish asbe
print(name[1 :])  # is same as print(name[ 1: 4])

print(name[: 4])  # is same as print(name[ 0 : 4])


print(char[0 : 7 : 2])  # output asbe cmue

"""eta te 0 ta holo start 7 ta holo end but excluding 7 r 2 ta holo skip
means c ta nile setar number 0 so er por amk 2 number ta nite hoba means m 
er por abar 2 add hoba r amk 4 no ta nite hbe mean u
er por abar 2 add hoba r amk 6 no ta nite hbe mean 
er por r thakleo neoa jabe na karon excluding 7 e ses """ 
