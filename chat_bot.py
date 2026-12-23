import dotenv
import os
from openai import OpenAI
from transformers import AutoTokenizer


dotenv.load_dotenv()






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
            messages = self.messages
        )

        answer = response.choices[0].message.content

        self.messages.append({
                'role': 'assistant',
                'content': answer
            })

        self.total_tokens += response.usage.total_tokens
        self.input_tokens += response.usage.prompt_tokens
        self.output_tokens += response.usage.completion_tokens

        return answer,self.messages

    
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
               
            bot_answer , messages = self.bot(user_input)



            formatted = encoding.apply_chat_template(
                messages,
                tokenize=False,
                add_generation_prompt=False
            )
            formatted_count = len(encoding.encode(formatted,add_special_tokens = False))


            print("RAW TOKEN COUNT: - ",token_count)
            print("FORMATTED PROMPT TOKENS",formatted_count)
            print(repr(formatted))

            print(bot_answer)




    def report(self):

        for message in self.messages:
            print(message)


        print(f'Total Cost = {self.input_tokens*0.5+self.output_tokens*1}')

        print(f'Total consumed tokens : - {self.total_tokens}')
        print(f'Total input token : - {self.input_tokens}')
        







def main():
    myBot = ChatBot()
    myBot.chat()
    myBot.report()



if __name__ == '__main__':
    main()
