import time
import random

sentences = [
    "The quick brown fox jumps over the lazy dog.",
    "Python is a powerful programming language.",
    "Typing tests help improve your speed and accuracy."
]
def accuracy_test(user_input, sentence):
    user_words = user_input.split()
    sentence_words = sentence.split()
    correct_words = sum(1 for u, s in zip(user_words, sentence_words) if u == s)
    accuracy = (correct_words / len(sentence_words)) * 100
    return accuracy
def typing_test():
    sentence = random.choice(sentences)
    print("type the fallowing sentence :")
    print (sentence)
    input("press enter when you are ready to start typing...")
    start_time = time.time()
    end_time = time.time()
    user_input = input("\nstart typing:\n")
    time_taken = end_time - start_time
    time_taken_in_seconds = time_taken
    word_count = len(sentence.split())

    print("results:")
    print(f"time taken : {time_taken}seconds")
    print(f"word count : {word_count}")
    print(f"your typing speed : {word_count / (time_taken/60): .2f} words per minute")
    print(f"accuracy : {accuracy_test(user_input, sentence): .2f}%")



    


typing_test()














