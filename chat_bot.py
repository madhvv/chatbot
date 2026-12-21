import dotenv
import os
from openai import OpenAI


dotenv.load_dotenv()



llm = OpenAI(
    api_key = os.getenv('GROQ_API_KEY'),
    base_url = 'https://api.groq.com/openai/v1'
)

messages = []

def bot(message):
    messages.append({
            'role': 'user',
            'content': message
        })
    
    response = llm.chat.completions.create(
        model='openai/gpt-oss-20b',
        messages = messages
    )

    answer = response.choices[0].message.content

    messages.append({
            'role': 'assistant',
            'content': answer
        })

    return answer

def chat(): 
    while True:
        user_input = input("Ask something ( press q to quit ) : ")
        if user_input == 'q':
            print("THANKYOU FOR USING THE CHATBOT")
            break

        bot_answer = bot(user_input)
        print(bot_answer)


def main():
    chat()



if __name__ == '__main__':
    main()


