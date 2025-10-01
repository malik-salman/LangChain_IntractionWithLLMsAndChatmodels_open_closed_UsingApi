from langchain_huggingface.llms import HuggingFaceEndpoint
from dotenv import load_dotenv

load_dotenv()

llm = HuggingFaceEndpoint(
    repo_id="TinyLlama/TinyLlama-1.1B-Chat-v1.0",
    task='text-generation',
    # Remove the llm_kwargs parameter entirely
)

result = llm.invoke("What is the capital of India")
print(result)