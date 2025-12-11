# Objective
# To create a conversational AI assistant using Python’s core logic - string
# matching, functions, dictionaries, and loops.
import datetime
import time
present_time = datetime.datetime.now().hour
if present_time <12:
    print("Good Morning")
elif present_time <17:
    print("Good Afternoon")
elif present_time <20:
    print("Good Evening")
else:
    print("Good Night")




print ("welcome to MINI Chatbot")
print ("HI, I am MINI ,you can ask me some basic questions")
print ("Type bye to exit MINI chatbot")

# memory creation

response = {
    "hello": "Hi there!, Welcome to MINI . How can i help you?",
    "how are you": "I am fine , Thanks, how can i assist you ?",
    "who are you ": " I am MINI , your personal small chatbot assistant.",
    "motivate me": " Never give up, great things take time .",
    "happy": "Great to hear that!",
    "who created you ?": " I am created by Harsh Tiwari",
    "bye": " Goodbye! Have a great day"
}
# Response from bot
def getResponseOfBot(userQuestion):
    userQuestion = userQuestion.lower()
    for eachKey in response:
        if eachKey in userQuestion:
            return response[eachKey]
    return " I am not able to tell that right now.,I will learn it soon. "
#user input
while True:
    user_input = input("please ask your question : \n")
    reply =  getResponseOfBot(user_input)
    print("MINI:",reply)
    if "bye" in user_input.lower():
        break