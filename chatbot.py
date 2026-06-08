import tkinter as tk
from tkinter import scrolledtext
import random
import datetime

window = tk.Tk()
window.title("Smart AI Chatbot")
window.geometry("750x650")

chat_area = scrolledtext.ScrolledText(
    window,
    wrap=tk.WORD,
    width=85,
    height=30,
    font=("Arial", 12)
)

chat_area.pack(padx=10, pady=10)
chat_area.config(state='disabled')

user_entry = tk.Entry(window, width=65, font=("Arial", 12))
user_entry.pack(side=tk.LEFT, padx=10, pady=10)

greetings = [
    "Hello! How are you today?",
    "Hi! Nice to talk with you.",
    "Hey! How can I help you?"
]

happy_responses = [
    "That's wonderful!",
    "I am happy to hear that.",
    "Great! Keep smiling."
]

sad_responses = [
    "Don't worry. Everything will be okay.",
    "Stay positive and strong.",
    "I am here for you."
]

unknown_responses = [
    "Interesting...",
    "Can you tell me more?",
    "I understand.",
    "Oh nice!"
]

jokes = [
    "Why do programmers hate nature? Too many bugs!",
    "Why was the computer cold? It forgot to close windows.",
    "Python programmers don't byte, they hiss.",
    "Why did the computer go to the doctor? Because it caught a virus!",
    "Why was the math book sad? Because it had too many problems."
]

dictionary = {

    "python": "Python is a high-level programming language.",

    "ai": "Artificial Intelligence is the simulation of human intelligence.",

    "chatbot": "A chatbot is a software application that communicates with users.",

    "algorithm": "An algorithm is a step-by-step procedure used to solve a problem.",

    "computer": "A computer is an electronic device used to process data.",

    "database": "A database is an organized collection of data.",

    "internet": "The Internet is a global network connecting computers worldwide."
}

def display_message(sender, message):

    chat_area.config(state='normal')
    chat_area.insert(tk.END, sender + ": " + message + "\n\n")
    chat_area.config(state='disabled')

    chat_area.yview(tk.END)

    with open("chat_history.txt", "a") as file:
        file.write(sender + ": " + message + "\n")

def chatbot():

    user_text = user_entry.get().lower()

    display_message("You", user_text)

    if user_text in ["hello", "hi", "hey"]:

        bot_reply = random.choice(greetings)

    elif "your name" in user_text:

        bot_reply = "My name is SmartBot."

    elif "how are you" in user_text:

        bot_reply = "I am doing great. Thanks for asking!"

    elif "depressed" in user_text or "depression" in user_text:

        bot_reply = """
I am sorry that you are feeling this way.

Remember that difficult phases are temporary.

You are stronger than you think, and things can improve slowly step by step.
"""

    elif "brother" in user_text and "job" in user_text and "reject" in user_text:

        bot_reply = """
Support your brother emotionally and encourage him not to lose hope.

Many successful people faced rejection before achieving success.

Tell him that one rejection does not decide his future.

Better opportunities will come soon.
"""

    elif "friend" in user_text and "job" in user_text and "reject" in user_text:

        bot_reply = """
Be supportive and encourage your friend to stay confident.

Failures and rejections are part of success.

Motivate your friend to keep trying and never give up.
"""

    elif "job rejection" in user_text or \
         "rejected from my job" in user_text or \
         "i lost my job" in user_text or \
         "rejected from a job" in user_text:

        bot_reply = """
Job rejection is not the end of the journey.

Support yourself and remember that many successful people faced rejection before success.

"Failure is part of success."

Better opportunities will come.
"""

    elif "motivate" in user_text or "motivation" in user_text:

        bot_reply = "Of course. Tell me what you are going through."

    elif "study" in user_text or \
         "studies" in user_text or \
         "low marks" in user_text or \
         "weak in studies" in user_text or \
         "failed in exam" in user_text or \
         "exam fear" in user_text or \
         "marks" in user_text or \
         "test" in user_text:

        bot_reply = """
Marks do not decide your intelligence or future.

Everyone learns at different speeds.

Focus on improvement instead of perfection.

"Success comes from consistent effort."

Believe in yourself and keep trying.
"""

    elif "breakup" in user_text or \
         "love failure" in user_text or \
         "heart broken" in user_text:

        bot_reply = """
Heartbreak is painful, but healing takes time.

Do not lose your self-worth because of one relationship.

Better days and better people will come into your life.
"""

    elif "family problem" in user_text or \
         "family issues" in user_text or \
         "problem at home" in user_text:

        bot_reply = """
Family struggles can feel heavy sometimes.

Stay calm, patient, and take things one step at a time.

"Tough times never last, but tough people do."
"""

    elif "fight with friends" in user_text or \
         "friend fight" in user_text or \
         "friends ignored me" in user_text or \
         "fought with my friend" in user_text or \
         "fight with my friend" in user_text or \
         "argument with friend" in user_text:

        bot_reply = """
Misunderstandings happen in friendships.

Communication and patience can solve many problems.

True friendships become stronger after understanding each other.

Do not let temporary anger destroy valuable relationships.
"""

    elif "lonely" in user_text or "alone" in user_text:

        bot_reply = """
Being alone sometimes helps us grow stronger.

You are valuable and important.

Better connections will come into your life.
"""

    elif "stress" in user_text or \
         "tired of life" in user_text or \
         "mental stress" in user_text:

        bot_reply = """
Please take care of yourself.

Rest when needed, but never give up.

"You have survived every difficult day until now."
"""

    elif "happy" in user_text:

        bot_reply = random.choice(happy_responses)

    elif "sad" in user_text or "upset" in user_text:

        bot_reply = random.choice(sad_responses)

    elif "angry" in user_text:

        bot_reply = "Please stay calm. Better moments will come."

    elif "tired" in user_text:

        bot_reply = "Take some rest and refresh yourself."

    elif "time" in user_text:

        current_time = datetime.datetime.now().strftime("%I:%M %p")
        bot_reply = "Current time is " + current_time

    elif "date" in user_text:

        current_date = datetime.datetime.now().strftime("%d-%m-%Y")
        bot_reply = "Today's date is " + current_date

    elif "exam" in user_text:

        bot_reply = "Prepare well and revise regularly. You can do it."

    elif "assignment" in user_text:

        bot_reply = "Try to complete assignments early."

    elif "attendance" in user_text:

        bot_reply = "Maintain attendance above 75%."

    elif "what is python" in user_text:

        bot_reply = "Python is a powerful programming language."

    elif user_text == "what is ai":

        bot_reply = "AI stands for Artificial Intelligence."

    elif "what is chatbot" in user_text:

        bot_reply = "A chatbot is a software that communicates with users."

    elif "meaning of" in user_text:

        word = user_text.replace("meaning of", "").strip()

        if word in dictionary:

            bot_reply = dictionary[word]

        else:

            bot_reply = "Sorry, I could not find the meaning of that word."

    elif "joke" in user_text or \
         "funny" in user_text or \
         "more jokes" in user_text or \
         user_text == "more":

        bot_reply = random.choice(jokes)

    elif "calculate" in user_text or \
         "calculation" in user_text or \
         "add" in user_text or \
         "subtract" in user_text or \
         "multiply" in user_text or \
         "divide" in user_text:

        try:

            expression = user_text

            expression = expression.replace("calculate", "")
            expression = expression.replace("calculation", "")
            expression = expression.replace("can you", "")
            expression = expression.replace("add", "")
            expression = expression.replace("subtract", "")
            expression = expression.replace("multiply", "")
            expression = expression.replace("divide", "")
            expression = expression.replace("?", "")
            expression = expression.replace("i want", "")
            expression = expression.replace("to", "")

            result = eval(expression)

            bot_reply = "The answer is " + str(result)

        except:

            bot_reply = "Please enter a valid mathematical expression."

    elif "thank you" in user_text or "thanks" in user_text:

        bot_reply = "You're welcome!"

    elif "bye" in user_text:

        bot_reply = "Goodbye! Have a wonderful day."

        display_message("Bot", bot_reply)

        window.quit()

        return

    else:

        bot_reply = random.choice(unknown_responses)

    display_message("Bot", bot_reply)

    user_entry.delete(0, tk.END)

send_button = tk.Button(
    window,
    text="Send",
    width=15,
    command=chatbot
)

send_button.pack(side=tk.LEFT, padx=5)

display_message("Bot", "Hello! I am SmartBot.")

window.mainloop()
