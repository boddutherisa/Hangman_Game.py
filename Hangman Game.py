#Hangman Game
import random #generating a word
import hangman_stages
import words_file
print("Hello Welcome to the Hangman Game!")
lives=6
print("you have 6 lives only")
word=random.choice(words_file.words)
word_len=len(word)
display=[]
for i in range(0,word_len):
    display+="_"
print(display)
game_over=False
while not game_over:
  guess=input("enter the guessing letter:")
  guess.lower()   
  for positions in range(word_len): 
    position=word[positions]
    if guess == position :
     display[positions]=guess
  print(display)
  if guess not in word:
   lives-=1
   print(f"you have {lives} lives only ")
   if lives==0:
      game_over=True
      print("you lose")
      print(f"oh try next time your word is {word}")
  if  "_" not in display:
    game_over=True
    print("you ae win")   
  print(hangman_stages.stages[lives])  


