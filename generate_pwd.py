import random
import string

def generate_password(min_length,numbers=True,special_character=True):
    letters=string.ascii_letters
    digits=string.digits
    special=string.punctuation


    characters=letters

    if numbers:
        characters+=digits

    if special_character:
        characters+=special

    pwd=""
    meets_criteria=False
    has_number=False
    has_special=False

    while not meets_criteria or len(pwd)<min_length:
        new_char=random.choice(characters)
        pwd+=new_char

        if new_char in digits:
            has_number= True
        elif new_char in special:
            has_special=True

        meets_criteria=True
        if numbers:
            meets_criteria=has_number
        if special_character:
            meets_criteria=has_special
    
    return pwd

password=generate_password(20)

print(password)