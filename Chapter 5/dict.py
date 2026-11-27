marks = {
    "Anish": 100,
    "Harry": 67,
    "Golu": 34,
    0 : "Sayan"
}

# # print(marks, type(marks))
# # print(marks["Anish"]) # Dictionaty is mutuable

# # # print(marks.values())

# # marks.update({"Anish" : 99 , "Renuka": 100})

# # print(marks.get("Harry")) # Output 67
# # print(marks["Harry"]) # Output 67


# print(marks.get("Harry2")) #  Gives NONE
# print(marks["Harry2"])  #Gives an error
x = marks.pop("Harry")

print(x)
print(marks)

# a = [10, 20, 30, 40, 50]

# x = a.pop(2)  # POP er kaj holo 1 ta element ke alada kore shortout korbe
# #POP dictionary or list 2 to tei use kora jai

# print(x) 
# print(a)

