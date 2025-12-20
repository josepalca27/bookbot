def count_words(text):
    
    words = text.split()
    return len(words)

def character_count(text):
    
    characters = {}

    for char in text:
        if char.isalpha():
            new_char = char.lower() 
            if(new_char in characters):
                characters[new_char] += 1
            else:
                characters[new_char] = 1
    
    return characters

def sorted_chars(characters):
    
    sorted_list = []

    for char, num in characters.items():
        dictionary = {
            'char': char,
            'num': num
        }
        sorted_list.append(dictionary)


    sorted_list.sort(reverse=True, key=sort_on)
    return sorted_list

def sort_on(dictionary):
    return dictionary['num']

