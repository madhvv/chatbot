import dotenv
import os
from openai import OpenAI


dotenv.load_dotenv()






class ChatBot:

    def __init__(self):
        self.llm = OpenAI(
        api_key = os.getenv('GROQ_API_KEY'),
        base_url = 'https://api.groq.com/openai/v1'
        )

        self.messages = []
        self.total_tokens = 0


    def bot(self,message):
        self.messages.append({
                'role': 'user',
                'content': message
            })
        
        response = self.llm.chat.completions.create(
            model='openai/gpt-oss-20b',
            messages = self.messages
        )

        answer = response.choices[0].message.content

        self.messages.append({
                'role': 'assistant',
                'content': answer
            })

        self.total_tokens += response.usage.total_tokens

        return answer

    
    def chat(self): 
        while True:
            user_input = input("Ask something ( press q to quit ) : ")

            if user_input == 'q':
                print("THANKYOU FOR USING THE CHATBOT")
                break

            bot_answer = self.bot(user_input)
            print(bot_answer)

    def report(self):

        for message in self.messages:
            print(message)

        print(f'Total consumed tokens : - {self.total_tokens}')
        







def main():
    myBot = ChatBot()
    myBot.chat()
    myBot.report()



if __name__ == '__main__':
    main()
