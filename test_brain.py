from brain import think
from voice.speak import speak


if __name__ == "__main__":
    print("Type your questions for Nova (Ctrl+C to exit).")
    try:
        while True:
            q = input("You: ")
            reply = think(q)
            print("Nova:", reply)
            speak(reply)
    except KeyboardInterrupt:
        print("\nExiting test brain.")