import datetime
import time


name=input("welcome , Enter your name : ")
current_time=datetime.datetime.now()

present_hour=current_time.hour
present_minute=current_time.minute
present_second=current_time.second
if 5<=present_hour<12:
    print("Good morning ",name)
elif 12<=present_hour<17:
    print("Good afternoon ",name)
elif 17<=present_hour<20:
    print("Good night ",name)
else:
    print("Good night ",name)




print(" HELLO! Welcome to your chat bot ")
print(" you can ask me question ,Type 'bye' to exit from the bot ")
# chat bot memory creation dictionary of response
responses = {
"hello":"How may i help you ?",
"how are you":"I am very fine thank you",
"who are you":"I am smart AI chat bot ",
"motivate me":"keep going every bug of your project makes you better developer",
"happy":"Great to hear that",
"function":"chap 7",
"thank you":"Welcome i am always ready to help you "
}
#function for reply section
def getResponseofbot(user_question):
    user_question=user_question.lower()
    replies =[]
    for each_key in responses:
        if each_key in user_question:
            replies.append(responses[each_key])

    if replies:
        return "\n".join(replies)

    return" I AM NOT ABLE TO TELL YET , WILL UPDATE SOON  "



#take user input
#input till bye
while True:
    user_input=input("Please ask your question : ")
    #reply
    if user_input.lower() == "bye":
        print("Bot response: Goodbye !,Have a nice day")
        break

    reply=getResponseofbot(user_input)
    print("Bot response : ")
    print(reply) 