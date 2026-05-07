# Lexical Analyzer for Parts of Speech

# Dictionaries for Parts of Speech

nouns = ["boy", "girl", "dog", "apple", "car"]
verbs = ["eat", "run", "drive", "play", "write"]
adjectives = ["big", "small", "red", "fast"]
pronouns = ["he", "she", "they", "we"]
prepositions = ["in", "on", "under", "behind"]

# Input sentence
sentence = input("Enter a sentence: ")

# Convert sentence into words
words = sentence.lower().split()

print("\nLexical Analysis:\n")

# Check each word
for word in words:

    if word in nouns:
        print(word, "-> NOUN")

    elif word in verbs:
        print(word, "-> VERB")

    elif word in adjectives:
        print(word, "-> ADJECTIVE")

    elif word in pronouns:
        print(word, "-> PRONOUN")

    elif word in prepositions:
        print(word, "-> PREPOSITION")

    else:
        print(word, "-> UNKNOWN")