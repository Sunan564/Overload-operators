class flashcard:
    def __init__(self, word, meaning):
        self.word = word
        self.meaning = meaning
        def __str__(self):


            return self.word+' ( '+self.meaning+' )'
        
flash = []
print("welcome to flashcard application")

while(True):
    word = input("enter the name you want to add to flashcard : ")
    meaning = input("enter the meaning of the word : ")

    flash.append(flashcard(word, meaning))
    opinion = int("enter 0 , if u want to add another flashcard otherwise enter 1 : ")

    if(opinion):
        break

    print("\nYour flashcards")
    for i in flash:
        print(">", i)