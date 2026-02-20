PLACEHOLDER = "[name]"

with open("C:/Users/marty/OneDrive/Desktop/100 Days of python/Mail merge/invited_names.txt") as names_file:
    names = names_file.readlines()
    
with open("C:/Users/marty/OneDrive/Desktop/100 Days of python/Mail merge/starting_letter.txt") as letter_file:
    letter_contents = letter_file.read()
    for name in names:
        stripped_name = name.strip() 
        new_letter = letter_contents.replace(PLACEHOLDER, stripped_name)
        print(new_letter)
        with open(f"C:/Users/marty/OneDrive/Desktop/100 Days of python/Mail merge/letter_for{stripped_name}.txt", mode="w") as completed_letter:
            completed_letter.write(new_letter)
