def is_palindrome(word):

    if word == word[::-1]:
        return True
    else:
        return False

if __name__ == "__main__":  #this tells interpreter to execute the main() function when the program starts
    theWord = input("Enter the word -> ")
    print("Is it a palindrome ? ", is_palindrome(theWord) )

