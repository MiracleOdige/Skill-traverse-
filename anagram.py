word1 = str(input("Type in first word: "))
word2 = str(input("Type in second word: "))
if sorted(word1.lower()) == sorted(word2.lower()):
    print(f"True! {word1} and {word2} are anagrams.")
else:
    print(f"False! {word1} and {word2} are not anagrams.")
