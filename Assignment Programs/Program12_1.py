#1. Write a program which accepts one character and checks whether it is vowel or consonant.
#Input: a
#Output: Vowel

def CheckVowel(Char):
    if Char.lower() in "aeiou":
        print("Vowel")
    else:
        print("Consonant")

def main():
    Char = input("Enter a character : ")

    if len(Char) == 1 and Char.isalpha():
        CheckVowel(Char)
    else:
        print("Invalid Input")


if __name__ == "__main__":
    main()