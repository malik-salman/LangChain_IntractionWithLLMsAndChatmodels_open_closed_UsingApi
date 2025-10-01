# from langchain_openai import OpenAI
# from dotenv import load_dotenv
# load_dotenv 
# llm = OpenAI(model='gpt-3.5-turbo-instruct')
# result=llm.invoke("What is the capital of India ")
# print(result)
import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI  # Assuming you're using this

# --- STEP 1: Load the .env file ---
# This line finds the .env file and loads its contents into the environment variables
load_dotenv() 

# --- STEP 2: Verify it's loaded (Optional but recommended) ---
# Check if the key is now in the environment
api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    print("Error: OPENAI_API_KEY not found after loading .env. Check your .env file.")
    exit()
else:
    # Print a partial key to confirm it loaded (DO NOT print the whole key)
    print(f"OPENAI_API_KEY successfully loaded (starts with: {api_key[:4]}...)")


# --- STEP 3: Initialize the model ---
# ChatOpenAI (and many other LangChain components) will automatically look 
# for the OPENAI_API_KEY in the environment if you don't pass it explicitly.
llm = ChatOpenAI(model="gpt-3.5-turbo-instruct") 

result=llm.invoke("What is the capital of India ")
print(result)

# Continue with your LangChain code...