def simple_chatbot():
    print("==================================================")
    print("🤖 Chatbot: Hello! Main ek rule-based chatbot hoon.")
    print("🤖 Chatbot: Aap mujhse baat kar sakte hain. (Quit karne ke liye 'bye' likhein)")
    print("==================================================\n")

    # Loop chalayein taake chatbot chalta rahe jab tak user 'bye' na kahe
    while True:
        # User se input lein aur .lower() use karein taake capital letters ka masla na ho
        user_input = input("👤 Aap: ").strip().lower()

        # Rule 1: Agar user kuch na likhe
        if not user_input:
            print("🤖 Chatbot: Please kuch likhein taake main jawab de sakoon!\n")
            continue

        # Rule 2: Hello ka reply
        if "hello" in user_input or "hi" in user_input:
            print("🤖 Chatbot: Hi! Kaise hain aap?\n")

        # Rule 3: How are you ka reply
        elif "how are you" in user_input:
            print("🤖 Chatbot: I'm fine, thanks! Aap sunayein?\n")

        # Rule 4: Bye ka reply (Loop se exit hone ke liye)
        elif "bye" in user_input:
            print("🤖 Chatbot: Goodbye! Apna khayal rakhiyega.\n")
            break  # Is se chatbot band ho jayega

        # Rule 5: Agar chatbot ko samajh na aaye
        else:
            print("🤖 Chatbot: Maaf kijiyega, mujhe yeh samajh nahi aaya. Kya aap kuch aur pooch sakte hain?\n")

# Chatbot function ko run karne ke liye
if __name__ == "__main__":
    simple_chatbot()