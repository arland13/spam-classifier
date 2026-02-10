import os
import time
from spam_classifier import vectorize_word_array

if __name__ == "__main__":

    message = {}
    spam_message = {}

    while True:
        os.system("cls")
        print("Command menu")
        print("1. Write a sample letter other might people send you")
        print("2. Show your message")
        print("3. Show spam message")
        print("4. Quit program")
        command = input("input command menu: ")

        if command == "1":
            os.system("cls")
            sender_name = input("sender name: ")
            text = input("write message that sender send to you: ")
            preds = vectorize_word_array(text)
            label_map = {
                0: "Ham",
                1: "Spam"
            }
            labels = [label_map[int(p)] for p in preds]

            for val in labels:
                if val == "Ham":
                    message[sender_name] = text
                    print("you receive a message")
                    time.sleep(1)
                elif val == "Spam":
                    spam_message[sender_name] = text
                    print("spam message detected")
                    time.sleep(1)
        
        elif command == "2":
            while True:
                os.system("cls")
                if not message:
                    print("there is no message yet")
                    time.sleep(1)
                    break

                print(f"you have {len(message)} message")
                for num, sender in enumerate(message):
                    print(f"{num+1}. {sender}")
                    print(message[sender])
                    print("\n")
                
                input("press ENTER to command menu")
                break

        elif command == "3":
            while True:
                os.system("cls")
                if not spam_message:
                    print("there is no spam message yet")
                    time.sleep(1)
                    break

                print(f"you have {len(spam_message)} spam_message")
                for num, sender in enumerate(spam_message):
                    print(f"{num+1}. {sender}")
                    print(spam_message[sender])
                    print("\n")

                input("press ENTER to command menu")
                break

        elif command == "4":
            print("Goodbye 🖐🏾🖐🏾")
            break

        else:
            print("invalid command")