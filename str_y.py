#This code provides info about how to use strings in python 
#Python strings are immutable

s = "hi"
print(s[1])
print(len(s))
print(s + 'the""re')

pi = 3.14 
print('The values of the pi is:', pi)

raw = r'this\t\n and that'
print(raw)

raw = """this and that 
this is how it is """

print(raw)
print(raw.upper())
print(raw.isalpha())
print(raw.isspace())
print(raw.startswith("this"))
print(raw.find('it'))

val = 2.8596
print(f'the value is= {val*2:.2f}')

address_book = [{'name': 'kevin', 'add': '15 park avenue', 'bonus': 50},
                {'name': 'joseph', 'add': 'richie street', 'bonus':  100}]

for person in address_book:
    print(f'{person["name"]:8}  {person["add"]:5}   {person["bonus"]:>50}')

