sentence = "hello my name is samy."
length = 0
words = 1
vows = 0
for x in sentence:
    length += 1
    if x == " ":
        words += 1
    if x in "aeiouAEIOUyY":
        vows += 1
    if x == ".":
        break
print("there are " + str(length))
print("there are " + str(words) + " words")
print("there are " + str(vows) + " vowels")