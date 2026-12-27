# Exceeding Requirements
# -------------------------------------------------------------------------
# 1. Added a custom, dynamic user feedback messaging system in main() 
#    that explains exactly why a password received its current strength rating.
# 2. Implemented an enhanced length classification tier that provides distinct 
#    feedback for ultra-secure passwords (lengths >= 20 characters).
# -------------------------------------------------------------------------


LOWER=["a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n", "o", "p", "q", "r", "s", "t", "u", "v", "w", "x", "y", "z"]
UPPER=["A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M", "N", "O", "P", "Q", "R", "S", "T", "U", "V", "W", "X", "Y", "Z"]
DIGITS=["0","1","2","3","4","5","6","7","8","9"]
SPECIAL=["!", "@", "#", "$", "%", "^", "&", "*", "(", ")", "-", "_", "=", "+", "[", "]", "{", "}", "|", ";", ":", "'", "\"", ",", ".", "<", ">", "?", "/", "\\","`", "~"]


def word_in_file(word, filename, case_sensitive=False):
    with open(filename, "r", encoding="utf-8") as file:

        for line in file:
            cleaned_line = line.strip()

            if case_sensitive == False:
               if word.lower() == cleaned_line.lower():
                    return True

            else:
                if word == cleaned_line:
                    return True

    return False

def word_has_character(word, character_list):
    for letter in word:
         if letter in character_list:
           
           return True
    return False

def word_complexity(word):
    complexity = 0

    if word_has_character(word, LOWER):
        complexity += 1

    if word_has_character(word, UPPER):
        complexity += 1

    if word_has_character(word, DIGITS):
        complexity += 1

    if word_has_character(word, SPECIAL):
        complexity += 1

    return 1 + complexity

def password_strength(password):


    if word_in_file(password, "wordlist.txt") == True:
        return 0
    
    if len(password) < 10:
        return 1
   
    if len(password) > 15:
            return 5
    
    score= word_complexity(password)
    return score

def main():

    user_password = ""
    while user_password.lower() != "q":
        user_password = input("Please enter your password (or 'q' to quit): ")
       

        if user_password.lower() !="q":

            strength = password_strength(user_password)
            score = word_complexity(user_password)
            
            if strength == 0:
                message = "Password is a commonly used password and is not secure."
            
            elif strength == 1:
                message = "Password is too short."

            elif strength == 5:
                if len(user_password) >= 20:
                    message = "Password is super secure and extra long!."

            else:
                message = "Password has excellent length and character variety."

        else:
            message = "Password is okay, but could be improved."
            
        print(f"Password Complexity Score: {score}")
        print(f"Password Strength: {strength}")
        print(f"Additional Message: {message}")
        print(f"You entered: {user_password}\n")
        
    print("Goodbye!")

    


if __name__ == "__main__":
    main()