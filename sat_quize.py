words ={
    "Integer": "butun son",
    "Prime number": "tub son",
    "Remainder": "qoldiq",
    "Equation": "tenglama",
    "Slope": "burchak koeffitsiyenti"
}
score = 0
for eng, uzb  in words.items():
 answer= input(f"what does '{eng}' mean? ")
 if answer.lower().strip() == uzb:
      print("Correct")
      score += 1
 else:
      print(f"Wrong! Answer: {uzb}")
print(f"\nyour final score: {score} / {len(words)}")