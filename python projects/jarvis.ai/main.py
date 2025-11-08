import pyttsx3
import datetime
import speech_recognition as sr
import wikipedia
import webbrowser
import os 
import random
import smtplib
import time

def speak(audio):
    time.sleep(0.2)
    engine = pyttsx3.init('sapi5')
    voices = engine.getProperty('voices')
    engine.setProperty('voice', voices[0].id)
    engine.setProperty('rate', 180)
    print(f"[Speaking]: {audio}")
    engine.say(audio)
    engine.runAndWait()



def wishme():
    hour=int(datetime.datetime.now().hour)
    if hour>=0 and hour<12:
        greeting="Good Morning!"
    elif hour>=12 and hour<18:
        greeting="good afternoon!"
    else:
        greeting=("good evening!")
    speak(f"{greeting} i am jarvis sir. Please tell me how may i help you")

def takecommand():
    '''it take microphone input from the user and returns string output'''
    r=sr.Recognizer()
    with sr.Microphone() as source:
        print('Listening....')
        r.pause_threshold=0.8
        r.energy_threshold = 4000
        r.dynamic_energy_threshold = False
        audio=r.listen(source)
    try:
        print("recognizing..")
        query=r.recognize_google(audio, language='en-in')
        print(f"user said:{query}\n")
    except Exception as e:
        print(f"{e} say that again please...")
        return "None"
    return query 
def sendEmail(to, content):
    server=smtplib.SMTP("smtp.gmail.com",587)
    sender="vivaan.g121@gmail.com"
    server.ehlo()
    server.starttls()
    with open('data.txt','r') as f:
        password=f.read().strip()
    server.login(sender, password)
    server.sendmail(sender,to,content)
    server.close()

    

    

    

   

if __name__ == "__main__":
    wishme()
    while True:# LOGIC FOR executing taskd based on queries of the user 
        
        query = takecommand()
        if not query or query.strip().lower() == "none":
            continue
        query = query.lower()
        print(f"[DEBUG] You said: {query}")


        if 'wikipedia' in query:
            speak("searching wikipedia...")
            query=query.replace("wikipedia","")
            try:
                results=wikipedia.summary(query, sentences=3)
                speak("according to wikipedia")
                print(results)
                for sentence in results.split('.'):
                    speak(sentence)
            except Exception as e:
                print(e)
                speak("could not find results for that")
        elif 'open youtube'in query:
            speak("opening youtube enjoy!")
            try:
                webbrowser.open("youtube.com")
            except Exception as e:
                print(e)
                speak("could not open youtube.com")
        elif 'open google'in query:
            speak("opening google enjoy!")
            try:
                webbrowser.open("google.com")
            except Exception as e:
                print(e)
                speak("could not open google")
        elif 'open chatgpt' in query:
            speak('opening chatgpt')
            try:
                webbrowser.open("chatgpt.com")
            except Exception as e:
                print(e)
                speak("could not open chatgpt")
        # PLAY MUSIC 
        elif 'play music' in query:
            speak("playing music")
            try:
                music_dir='C:\\Users\\hp\\Music\\songs'
                songs=os.listdir(music_dir)
                print(songs)
                num=random.randint(0,len(songs)-1)
                os.startfile(os.path.join(music_dir, songs[num]))
            except Exception as e:
                print(e)
                speak("could not play music")
        elif 'the time' in query:
            strtime=datetime.datetime.now().strftime("%H:%M:%S")
            speak(f"sir the time is {strtime}")

        elif 'open code' in query:
            codepath="C:\\Users\\hp\\AppData\\Local\\Programs\\Microsoft VS Code\\Code.exe"

            speak("opening vs code")
            try:
                os.startfile(codepath)
            except Exception as e:
                print(e)
                speak("could not open code")
        elif "email to vivan" in query:
            speak("yes what should i say")
            content=takecommand()
            try:
                
                to="vivaan.g121@gmail.com"
                sendEmail(to, content)
                speak("email has been sent")
            except Exception as error:
                print(error)
                speak("could not send the email")
        elif 'create' in query and 'file' in query:
            speak("what should i write in that file")
            content=takecommand()
            if content.lower() and content !='none':
                try:
                    with open('data.txt','w') as file:
                        file.write(content)
                    speak("file has been created")
                    
                except Exception as e:
                    print(e)
                    speak("cannot create file ")
            else:
                speak('i did not catch that')
        elif 'exit' in query or 'quit' in query:
            speak("bye sir")
            break 
       
    

            
           
