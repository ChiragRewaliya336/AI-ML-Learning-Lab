letter ='''Dear <|name|>,
You are selected!
Thanks & Regards,'''

name = input("Enter your name: ")
print(letter.replace("<|name|>", name))
print(letter)