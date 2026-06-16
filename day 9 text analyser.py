sentence = input("Enter a sentence:")

def count_vowels(sentence):
    vowels = "aeiouAEIOU"
    count = 0
    for ch in sentence:
        if ch in vowels:
            count += 1
    return count

def count_words(sentence):
    words = sentence.split()
    return len(words)

def is_palindrome(sentence):
    cleaned = ''.join(ch.lower() for ch in sentence if ch.isalnum())
    return cleaned == cleaned[::-1]
    
def most_common_char(sentence):
    char_count = {}
    for ch in sentence:
        if ch.isalnum():
            char_count[ch] = char_count.get(ch, 0) + 1
    most_common = max(char_count, key=char_count.get)
    return most_common, char_count[most_common]


def analyze(sentence):
    print("========= Analysis Results =========")
    print(f"Original sentence: {sentence}")
    print(f"Cleaned sentence : {''.join(ch for ch in sentence if ch.isalnum())}")
    print(f"Characters       : {len(sentence)}")
    print(f"vowels           : {count_vowels(sentence)}")
    print(f"words            : {count_words(sentence)}")
    print(f"palindrome       : {'True' if is_palindrome(sentence) else 'False'}")
    common_char, frequency = most_common_char(sentence)
    print(f"Most common character: '{common_char}' with frequency {frequency}")
    print("====================================")
analyze(sentence)
    