from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from ai.ai_config import LLM_MODEL
from dotenv import load_dotenv
load_dotenv()

llm = ChatOpenAI(
    model=LLM_MODEL,
    temperature=0
)

def call_llm(user_prompt, system_prompt=None, output_schema=None):
    llm_with_structured_output = llm.with_structured_output(output_schema)
    prompt = ChatPromptTemplate.from_messages([
        ("system", system_prompt),
        ("user", "Query: {query}")
    ])
    chain = prompt | llm_with_structured_output
    response = chain.invoke({"query": user_prompt})
    return response


if __name__ == "__main__":
    print(call_llm("What are the side effects of natural disaster on human life?"))