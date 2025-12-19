sentence = input("Type in your sentence here = ")
words = len(sentence.split())
chars = len(sentence)

chars_no_spaces = chars_no_spaces = len(sentence.replace(" ", ""))

print(f"Words: {words}, Char: {chars}, Chars (no space): {chars_no_spaces}")