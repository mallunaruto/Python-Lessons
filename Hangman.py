import random
word_list=["boy","alpaha","bravo","gamma"]
chosen_word=random.choice(word_list)
print(chosen_word)
placeholder=["_"]*len(chosen_word)
print("".join(placeholder))

test=""
x=0
user_life=1
while user_life<7 and not test==chosen_word:
    print("user guess a letter")
    guess=input().lower()
    z=0
    check=0

    for y in chosen_word:
        
        if(y==guess):
            placeholder[z]=guess
            z+=1
            check+=1
        else:
            z+=1
            

    
    print("".join(placeholder))
    test="".join(placeholder)
    if test==chosen_word:
        print("Congratulations")
    if check==0:
        user_life+=1
        print(f"Wrong letter,{7-user_life} remaining")
