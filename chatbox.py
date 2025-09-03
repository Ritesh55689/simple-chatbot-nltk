import nltk
from nltk.chat.util import Chat,reflections
pairs= [
    [
        r"Hello|Hi|Hy",
        ["Hello,How are you today ?"]
    ],
    [
        r"I'm fine",
        ["Glad to hear that,how can i help you?"]
    ],
    [
        r"How are you ?",
        ["I am good."]
    ],
    [
        r"Who are you",
        ["I am your chatbot"]
    ],
    [
        r"What is your name ?",
        ["My name is AI Assistant",]
    ],
    [
        r"I want to make an appointment",
        ["Sure,Which city ?"]
    ],
    [
        r"sahranpur,UP",
        ["Ok,date and time please",]
    ],
    [
        r"Friday 15 October",
        ["Your booking is confirmed"]
    ],
    [
        r"Thanks",
        ["you are welcome"]
    ],
    [
        r"Exist",
        ["It was my pleasure to help you.Please,come again!"]
    ],
]
print("Please,Write anything to start the chat.")
chat=Chat(pairs)
chat.converse()