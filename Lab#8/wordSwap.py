# Ian Ressler 11/5/25
# This takes sentences from a user and has words replaced by other words chosen by user

import random

def word_swap(sentence):
    words = sentence.split()
    new_words = set(words)
    swap_dict = {}
    for word in new_words:
        swap_dict[word] = random.choice(words)
    
    print(swap_dict)

    new_sentence = " ".join([swap_dict[word] for word in words])
    print("\nSwap sentence: ")
    print(new_sentence)

def main():
    sentence = input("Enter a sentence: ")
    word_swap(sentence)

if __name__ == "__main__":
    main()
    