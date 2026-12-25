import dotenv
import os
from openai import OpenAI
from transformers import AutoTokenizer
import time


dotenv.load_dotenv()




#chatbot
class ChatBot:

    def __init__(self):
        self.llm = OpenAI(
        api_key = os.getenv('GROQ_API_KEY'),
        base_url = 'https://api.groq.com/openai/v1'
        )
        self.messages = []

        self.total_tokens = 0
        self.input_tokens = 0
        self.output_tokens = 0

    def bot(self,message):
        self.messages.append({
                'role': 'user',
                'content': message
            })
        
        response = self.llm.chat.completions.create(
            model='openai/gpt-oss-20b',
            messages = self.messages,
            stream = True
        )

        response_text = ''
        
        for chunk in response: 
            if chunk.choices:
                delta = chunk.choices[0].delta.content
                if delta:
                    print(delta,end='',flush = True)
                    response_text += delta
                    time.sleep(0.05)
            if chunk.usage:
                self.total_tokens += chunk.usage.total_tokens
                self.input_tokens += chunk.usage.prompt_tokens
                self.output_tokens += chunk.usage.completion_tokens

        print()



        self.messages.append({
                'role': 'assistant',
                'content': response_text
            })


    
    def chat(self): 

        encoding = AutoTokenizer.from_pretrained('openai/gpt-oss-20b')

        while True:
            user_input = input("Ask something ( press q to quit ) : ")

            if user_input == 'q':
                print("THANKYOU FOR USING THE CHATBOT")
                break

            token_count = len(encoding.encode(user_input))

            if token_count>10:
                print("Your prompt exceeded the limit , try a shorter one please ")
                continue


               
            self.bot(user_input)

            current_user_prompt = [{
                    'role': 'user',
                    'content': user_input
                }]

            #finding how much tokens are being used including the initial ugly header gpt adds
            formatted = encoding.apply_chat_template(
                current_user_prompt,
                tokenize=False,
                add_generation_prompt=False
            )
            formatted_count = len(encoding.encode(formatted,add_special_tokens = False))


            print("RAW TOKEN COUNT: - ",token_count)
            print("CURENT TOTAL PROMPT TOKENS SPENT",formatted_count)
            print(repr(formatted))






    def report(self):

        for message in self.messages:
            print(message)


        print(f'Total Cost = {self.input_tokens*0.5+self.output_tokens*1}')

        print(f'Total consumed tokens : - {self.total_tokens}')
        print(f'Total input token : - {self.input_tokens}')
        print(f'Total output tokens :  - {self.output_tokens}' )
        







def main():
    myBot = ChatBot()
    myBot.chat()
    myBot.report()



if __name__ == '__main__':
    main()
