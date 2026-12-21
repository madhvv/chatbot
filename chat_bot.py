import dotenv
import os
from openai import OpenAI


dotenv.load_dotenv()



llm = OpenAI(
    api_key = os.getenv('GROQ_API_KEY'),
    base_url = 'https://api.groq.com/openai/v1'
)

def bot(message):

    response = llm.chat.completions.create(
        model='openai/gpt-oss-20b',
        messages = [{
            'role': 'user',
            'content': message
        }]
    )

    answer = response.choices[0].message.content

    return answer

def chat(): 
    history = ''  
    chatcount = 0  
    while True:
        user_input = input("Ask something ( press q to quit ) : ")
        if user_input == 'q':
            print("THANKYOU FOR USING THE CHATBOT")
            break

        bot_answer = bot(f"CURRENT HISTORY ( is empty if new chat ) : -{history}, CURRENT USER QUERY : - {user_input}" )
        print(bot_answer)
        chatcount+=1
        history += f"chatcount {str(chatcount)} : {user_input},"

def main():
    chat()



if __name__ == '__main__':
    main()


