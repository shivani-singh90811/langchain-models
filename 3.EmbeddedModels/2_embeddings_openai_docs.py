from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv
load_dotenv()

embeddings = OpenAIEmbeddings(model="text-embedding-3-large",dimensions = 32)

document = ["What is the capital of France?",
            "What is the capital of Germany?",
            "What is the capital of Italy?"]

result = embeddings.embed_documents(document)

print(str(result))