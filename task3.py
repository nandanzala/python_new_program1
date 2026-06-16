data = ['oNe','twO','three','f our','fiv E','s Ix','seaven','eight','nine','ten']

def camel_case(word):
    word = word.replace(" ", "")
    return word[:1].upper() + word[1:].lower()

def process_words(data):
    result = []
    for index, word in enumerate(data):
        cleaned = word.replace(" ", "").lower()
        if cleaned.startswith("s"):
            continue
        result.append({camel_case(word): index})
    return result

print(process_words(data))
