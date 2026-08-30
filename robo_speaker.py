import pyttsx3
engine = pyttsx3.init()
print("wellcome buddy to robo speaker2.0")
while True:
    x=input("Enter what you want me to speak: ")
    
    if x == "q":
        engine.say("bye bye buddy")
        engine.runAndWait()
        break
    engine.say(x)
    engine.runAndWait()
