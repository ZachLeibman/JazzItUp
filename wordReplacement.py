import wordChecker
from random import *
import playsound


class wordReplace:

    def __init__(self, song):
        self.song=song
        self.lyrics = wordChecker.wordChecker(self.song).convertSongtoParts()

    
   
    def lineStats(self): #counts all possible nouns verbs adjectives adverbs and numbers
        changeableWords = 0
        for word in self.lyrics:
                changeableWords += 1 if word[1] == ("NN" or "NNS") else 0
                changeableWords += 1 if word[1] == ("VB" or "VBD" or "VBG" or "VBN" or "VBP" or "VBZ") else 0
                changeableWords += 1 if word[1] == ("RB" or "RBR" or "RBS") else 0
                changeableWords += 1 if word[1] == ("JJ" or "JJR" or "JJS") else 0
                changeableWords += 1 if word[1] == ("CD") else 0 
    
        return changeableWords

    def changingWords(self):
        wordsChange=self.lineStats()
        changeChance = wordsChange/len(self.lyrics)*100 #random chance for word to be changed or remain the same (about 20%-50% depends on song length)

        for word in self.lyrics:
                if word[1] == ("NN") and randint(1, 100)>=changeChance: 
                    userIn = input("give me a noun:")
                    while not wordChecker.wordChecker.checkPartOfSpeech(self, userIn, "NN"):
                        userIn = input("Not a noun. Try again:")
                    else:
                        word[0] = userIn

                elif word[1] == ("NNS") and randint(1, 100)>=changeChance:
                    userIn = input("give me a plural noun:")
                    while not wordChecker.wordChecker.checkPartOfSpeech(self, userIn, "NNS"):
                        userIn = input("Not a plural noun. Try again:")
                    else:
                        word[0] = userIn

                elif word[1] == ("VB") and randint(1, 100)>=changeChance:
                    userIn = input("give me a verb:")
                    while not wordChecker.wordChecker.checkPartOfSpeech(self, userIn, "VB"):
                        userIn = input("Not a verb. Try again:")
                    else:
                        word[0] = userIn

                elif word[1] == ("RB") and randint(1, 100)>=changeChance:
                    userIn = input("give me an adverb:")
                    while not  wordChecker.wordChecker.checkPartOfSpeech(self, userIn, "RB"):
                        userIn = input("Not a adverb. Try again:")
                    else:
                        word[0] = userIn

                elif word[1] == ("JJ") and randint(1, 100)>=changeChance:
                    userIn = input("give me an adjective:")
                    while not wordChecker.wordChecker.checkPartOfSpeech(self, userIn, "JJ"):
                        userIn = input("Not a adjective. Try again:")
                    else:
                        word[0] = userIn

                elif word[1] == ("CD") and randint(1, 100)>=changeChance:
                    userIn = input("give me an number:")
                    while not wordChecker.wordChecker.checkPartOfSpeech(self, userIn, "CD"):
                        userIn = input("Not a number. Try again:")
                    else:
                        word[0] = userIn
                    
                else:
                    pass
        print (self.lyrics)
                
def selectSong(): 
    songPath = ""
    print("songs avalible: I Want It That Way, Dancing Queen, Mr Brightside, Sweet Caroline, Bohemian rhapsody")
    while len(songPath)==0:
        userInput = input("enter a song:")
        if userInput.lower().replace(" ", "") == "iwantitthatway": # converts input to lowercase and no spaces to avoid input errors
            songPath = "song_lyrics/IWITW_Song1.txt"
        elif userInput.lower().replace(" ", "")  == "dancingqueen":
            songPath = "song_lyrics/DQ_Song2.txt"
        elif userInput.lower().replace(" ", "")  == "mrbrightside":
            songPath = "song_lyrics/MB_Song3.txt"
        elif userInput.lower().replace(" ", "")  == "sweetcaroline":    
            songPath = "song_lyrics/SC_Song4.txt"
        elif  userInput.lower().replace(" ", "")  == "bohemianrhapsody":
            songPath = "song_lyrics/BH_Song5.txt"
        else:
            userInput = input("Song not avalible. Enter a song:") 
    return  songPath
       
def playAudio(songFile): 
    if songFile == "song_lyrics/IWITW_Song1.txt":
        playsound("audio_files/The Backstreet Boys - I Want It That Way (Karaoke Version) with Lyrics On Screen.mp3")
    elif songFile == "song_lyrics/DQ_Song2.txt":
        playsound("audio_files/ABBA - Dancing Queen (Karaoke Version).mp3")
    elif songFile == "song_lyrics/MB_Song3.txt":
        playsound("audio_files/The Killers - Mr. Brightside (Karaoke Version).mp3")
    elif songFile == "song_lyrics/SC_Song4.txt":
        playsound("audio_files/Neil Diamond - Sweet Caroline (Karaoke Version).mp3")
    else:
        playsound("audio_files/Queen - Bohemian Rhapsody (Karaoke Version).mp3")

            
def main():
    path=selectSong()

    obj = wordReplace(path)
    print(obj.changingWords())
    playAudio(path)

if __name__ == "__main__":
    main()
    