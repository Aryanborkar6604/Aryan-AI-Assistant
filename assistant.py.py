import pyttsx3
import speech_recognition as sr 
import datetime
import os
import wikipedia
import pywhatkit
import pyautogui
import pyjokes

# --- Initialization ---
engine = pyttsx3.init('sapi5')
voices = engine.getProperty('voices')

# Set voice property, safely checking for index
try:
    engine.setProperty('voice', voices[0].id)
except IndexError:
    print("Warning: Could not set default voice 0. Check pyttsx3 installation.")

# --- Core Functions ---

def speak(audio):
    """Speaks the given audio string."""
    engine.say(audio)
    engine.runAndWait()

def commands():
    """Listens for the user's command via microphone."""
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.pause_threshold = 1
        # Adjust for ambient noise to improve accuracy
        r.adjust_for_ambient_noise(source, duration=1.5) 
        try:
            audio = r.listen(source, timeout=5, phrase_time_limit=8)
        except sr.WaitTimeoutError:
            print("No speech detected within timeout.")
            return ""

    try:
        print("Wait for a moment...")
        # Recognize speech using Google Speech Recognition
        query = r.recognize_google(audio, language='en-in')
        print(f"You just said: {query}\n")
    except sr.UnknownValueError:
        print("Could not understand audio.")
        # Return empty string instead of "none" for cleaner logic
        query = ""
        # Don't prompt again here; let the main loop handle it.
    except Exception as e:
        print(f"Recognition error: {e}")
        query = ""
        
    return query

def wishings():
    """Greets the user based on the time of day."""
    hour = datetime.datetime.now().hour
    
    if 0 < hour < 12:
        greeting = "Good Morning ARYAN"
    elif 12 <= hour < 17:
        greeting = "Good Afternoon ARYAN"
    elif 17 <= hour < 21:
        greeting = "Good Evening ARYAN"
    else:
        greeting = "Good Night ARYAN"
        
    print(greeting)
    speak(greeting)
    speak("I am ready for your command.")

# --- Main Logic ---

def main():
    """The main execution loop for the voice assistant."""
    wishings()
    
    while True:
        query = commands().lower()
        
        # Skip command processing if no query was captured
        if not query:
            continue
        
        # Acknowledge the command if it's not an internal error
        # speak("Command received.") # Optional: adds a pause
        
        # 1. Time
        if 'time' in query:
            strTime = datetime.datetime.now().strftime("%I:%M %p") # Use 12-hour format
            print(strTime)
            speak(f"Sir, the time is {strTime}")

        # 2. Open Chrome (with error handling)
        elif 'open chrome' in query:
            speak("Opening Chrome application sir...")
            chrome_path = "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe"
            try:
                os.startfile(chrome_path)
            except FileNotFoundError:
                speak("Sorry, I couldn't find the Chrome application at the default location.")
                print(f"Error: Chrome not found at {chrome_path}")

        # 3. Wikipedia Search (improved robustness)
        elif 'wikipedia' in query:
            speak("Searching in Wikipedia...")
            try:
                # Strip the command part for a cleaner search
                search_query = query.replace("wikipedia", "").strip()
                if search_query:
                    # Fix typo and use 2 sentences
                    results = wikipedia.summary(search_query, sentences=2, auto_suggest=False, redirect=True)
                    speak("According to Wikipedia,")
                    print(results)
                    speak(results)
                else:
                    speak("Please tell me what you would like me to search on Wikipedia.")
            except wikipedia.exceptions.PageError:
                 speak(f"No results found for {search_query}. Please try a different query.")
            except Exception as e:
                speak("An error occurred while searching Wikipedia.")
                print(f"Wikipedia Error: {e}")

        # 4. Play YouTube
        elif 'play' in query:
            song_query = query.replace('play', '').strip()
            if song_query:
                speak(f'Playing {song_query} on YouTube.')
                pywhatkit.playonyt(song_query)
            else:
                speak("Please tell me what song or video you want to play.")

        # 5. Generic Search
        elif 'search' in query or 'google' in query:
            # Remove both search and google keywords to get a clean term
            search_term = query.replace("search", "").replace("google", "").strip()
            if search_term:
                speak(f"Searching Google for {search_term}")
                pywhatkit.search(search_term)
            else:
                speak("Please specify what you want me to search for.")

        # 6. Type command (Simplified for single input)
        elif 'type' in query:
            speak("Please tell me the text I should write.")
            text_to_write = commands()
            # Ensure the captured command is not empty
            if text_to_write:
                pyautogui.write(text_to_write)
                speak("I have finished typing, sir.")
            else:
                speak("I didn't hear anything to type.")

        # 7. Joke
        elif 'joke' in query:
            joke = pyjokes.get_joke()
            print(joke)
            speak(joke)

        # 8. Exit Program
        elif 'exit program' in query or 'stop listening' in query:
            speak("I am leaving sir, BYE!") 
            # Use break to exit the while loop cleanly
            break
            
        # 9. Default Response (for unknown commands)
        else:
            # Only respond if a non-empty query was received but not matched
            if query: 
                 speak("I'm sorry, I don't know how to perform that action yet.")
                 print(f"Unknown command: {query}")


if __name__ == "__main__" :
    main()
