# letter = '''
#     Dear <|Name|>,
#     You are selected!
#     <|Date|>
# '''

# print(letter.replace("<|Name|>" ,  "Anish") .replace("<|Date|>", "08 DECEMBER 2026"))



letter = '''
    Dear <|Name|>,
    You are selected!
    <|Date|>
'''

name = input("Enter your name: ")
date = input("Enter the date: ")

letter = letter.replace("<|Name|>", name)
letter = letter.replace("<|Date|>", date)

print(letter)