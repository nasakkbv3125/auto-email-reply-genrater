from langchain_anthropic import ChatAnthropic
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

llm = ChatAnthropic(
   model="claude-3-haiku-20240307",   # ✅ FIXED
    anthropic_api_key="api key"
)

prompt = ChatPromptTemplate.from_template("""
Analyze the email and do two things:

1. Identify intent (one word only)
2. Generate a reply

Format:
Intent: <intent>
Reply: <reply>

Email:
{email}
""")

chain = prompt | llm | StrOutputParser()

def process_email(email):
    return chain.invoke({"email": email})