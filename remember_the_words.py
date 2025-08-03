import random
import time
while True:
  word_bank = ['apple','car','technology','robot','degree','butterfly','engineerning','royal','equipment','advantage','guessing','water','japan','environment','website','sunday','kookoo','rapur','audisankara']
  word_to_remember = random.sample(word_bank,5)
  print("Memorize these words:")
  print(",".join(word_to_remember))
  print("\n you have 5 seconds to remember...!!!")
  time.sleep(5)
  print("\n" *5)
  print("Now type the words you remember (one at a time):")
  
  user_input = []
  score = 0
  for i in range(5):
      word = input(f"word {i+1}: ").strip().lower()
      user_input.append(word)
      if word in word_to_remember:
          score+=1
  print("\n game over..!")
  print(f" Your score: {score}/5")
  print("\nwords to remember:", ",".join(word_to_remember))
  print("Your answers:     ",",".join(user_input))
  
  play_again = input("\n Do you want to play Again? (Yes/No): ").strip().lower()
  if play_again != "yes":
      print("**Game Over**")
      break
   
  

          
  
