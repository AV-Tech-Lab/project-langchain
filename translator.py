from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv
import os


load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")

chat_model = ChatOpenAI(openai_api_key=api_key)
    
template = "You are a helpful assistant that translates {input_language} to {output_language}"
human_prompt = "{text}"

prompt = ChatPromptTemplate.from_messages([
    ("system", template),
    ("user", human_prompt)
])

messages = prompt.format_messages(input_language="English",
                                   output_language="French", 
                                   text="I love programming.")

result = chat_model.invoke(messages)

print(result.content)