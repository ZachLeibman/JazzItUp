from nltk.tag import pos_tag
from nltk.tokenize import word_tokenize
from pathlib import Path

class wordChecker:

    def __init__(self, inString): 
        self.input=inString
    
    def givePartOfSpeech(self, inStr): #used for getting individual words part of speech
        if " " in self.input:
            return "not one word" 
        else:
            return pos_tag(word_tokenize(inStr)) 
    
    def convertSongtoParts(self): #used for converting whole song lyrics into tuples and tokenizing pos of every word
        with open (self.input) as f:
            lines = f.readlines()
            lyrics = ''.join(lines)
        return pos_tag(word_tokenize(lyrics, preserve_line=True))

    def checkPartOfSpeech(self, givenWord, expectedPartSpeech): # checks for part of speech to be correct 
        word = self.givePartOfSpeech(givenWord)
        if word[0][1] == expectedPartSpeech:
            return True
        else:
            return False
        

    
def main():
    testWord = "books" # test methods and values
    testPhrase = "chat french pretty"
    testFile = Path("song_lyrics/DQ_Song2.txt")

    obj = wordChecker(testWord)
    print(obj.checkPartOfSpeech(testWord, "NNS"))


if __name__ == "__main__":
    main()
        
