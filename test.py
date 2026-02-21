import random

index = 0
fail = 0
end = 0
counter = 0

def hangedman():
    filename = f"hangedman{end}.txt"
    with open(filename, "r") as file_hangedman:
        for line in file_hangedman:
            print(line.rstrip())

rnd = random.randint(0,4)
with open('words.txt','r',encoding='utf-8') as file:
    words = [line.strip() for line in file]
random_words = words[rnd]
char_list = list(random_words)

with open('issues.txt','r',encoding='utf-8') as file_issue:
    issues = [line.strip() for line in file_issue]
random_issues = issues[rnd]

my_list = ['*'] * len(char_list)

hangedman()
print(random_issues)
print(my_list)

while index < len(char_list):
    
    game = input("введите букву: ")
    for k in char_list:
        if counter >= len(char_list): counter = 0
        
        if k == game: 
            char_list[counter] = '*'
            my_list[counter] = game
            index += 1
        else:
            if game not in my_list:
                fail +=1
            
        if fail == len(char_list):
            end +=1
            fail = 0

        counter +=1
        
    if end == 4:
        hangedman()
        print("Вы проиграли вас повесили")
        break
        
    fail = 0
    hangedman()
    print(my_list)
        
            
print('итатакимас спасибо за игру')