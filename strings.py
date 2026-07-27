# x = "python is a programming language"
# count_vowels=0
# count_spaces=0
# count_consonants=0
# count_special_char=0
# for i in x:
#     if i.isalpha():
#         if i in "aeiou":
#             count_vowels+=1
#         else:
#             count_consonants+=1
#     elif i == " ":
#         count_spaces+=1
#     else:
#         count_special_char+=1
# print(count_vowels,count_consonants,count_spaces,count_special_char)

# a = "python programmimg" 
# x = "".join(dict.fromkeys(a))     
# print(x)


text = "Python"
reversed_text = ""

for char in text:
    reversed_text = char + reversed_text  
print(reversed_text) 
