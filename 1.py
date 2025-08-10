#6552410005 กรรชัย สิงห์โคต
from chatterbot import ChatBot
from chatterbot.trainers import ListTrainer
import nltk
nltk.download('punkt_tab') 

chatbot = ChatBot('ThaiTourismBot')

trainer = ListTrainer(chatbot)

conversation = [
    "แห่เทียน", 
    "ประเพณีแห่เทียนเป็นประเพณีสําคัญประเพณีหนึ่งในเทศกาลเข้าพรรษา",
    "ประเพณีแห่เทียน", 
    "ประเพณีแห่เทียนเป็นประเพณีสําคัญประเพณีหนึ่งในเทศกาลเข้าพรรษา"
    "เเห่เทียน", 
    "ประเพณีแห่เทียนเป็นประเพณีสําคัญประเพณีหนึ่งในเทศกาลเข้าพรรษา"
    "ประเพณเเห่เทียน", 
    "ประเพณีแห่เทียนเป็นประเพณีสําคัญประเพณีหนึ่งในเทศกาลเข้าพรรษา"
]

trainer.train(conversation)

def run_chatbot():
    print("====================================================")
    print("ChatBot การท่องเที่ยวไทย โดย 6552410005 กรรชัย สิงห์โคต")
    print("====================================================")
    
    while True:
        user_input = input("\nกรุณาเลือกหมวดหมู่ที่คุณต้องการทราบ: ")
        
        response = chatbot.get_response(user_input)
        
        if float(response.confidence) > 0:
            print(f"คำถาม: {user_input}")
            print(f"คำตอบ: {response}")
        else:
            print("ฉันไม่แน่ใจเกี่ยวกับคําถามของคุณ กรุณาถามคําถามอื่น")
        
        another_question = input("ต้องการถามคำถามอื่นหรือไม่? (Y/N): ").lower()
        if another_question == 'n':
            print("ขอบคุณที่ใช้บริการ ChatBot!")
            break

run_chatbot()
