from pydantic import BaseModel
from typing import Literal,TypedDict
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI as genai

load_dotenv()

llm=genai(
    model="gemini-2.5-flash"
    )


def user_query(state:customer_state)-> customer_state:

    state['user_query']=str(input("enter your query:"))

    return state


class classify_problem(BaseModel):
    problem:Literal['reorder',
                    'return',
                    'refund',
                    'complaints',
                    'review',]
    
    extracted_context:str

def classifier(state:customer_state)-> customer_state:

    
    prompt = PromptTemplate(
    template="""
    You are a problem classifier.

    Classify the user query into exactly one category:

    - reorder
    - return
    - refund
    - complaints
    - review

    Query: {user_query}

    Return only the category name.
    """,
    input_variables=["user_query"]
)
                     

   

    
    

    formatted_prompt = prompt.format(
    user_query=state["user_query"]
)
    structured_llm=llm.with_structured_output(classify_problem)
    result=structured_llm.invoke(formatted_prompt)
    state['problem']=result.problem

    return state

def return_agent(state: customer_state) -> customer_state:

    prompt = PromptTemplate(
        template="""
        You are a return product agent.

        Analyze the {context} and extract:
        - return_reason
        - return_time

        Help the customer.
        """,
        input_variables=["context"]
    )

    formatted_prompt = prompt.format(
        context=state["extracted_context"]
    )

    ret_llm = llm.with_structured_output(
        return_schema
    )

    result = ret_llm.invoke(
        formatted_prompt
    )

    state["return_reason"] = result.return_reason
    state["return_time"] = result.return_time

    return state

def refund_agent(state:customer_state)->customer_state:

    prompt=PromptTemplate(
            template= '''you are a refund agent analyze the {context} and extract refund reason and refund summary
''',
          input_variables=['context']
    
 )


    formatted_prompt=prompt.format(
        context=state['extracted_context']
    )

    refund_llm=llm.with_structured_output(refund_Schema)
    result=refund_llm.invoke(formatted_prompt)

    return state
    

def complaints_agent(state:customer_state)->customer_state:
    prompt=PromptTemplate(
        template='''
                  you ara a complaint agent.
                  anayalyze the {context} and reply for the user complaint providing user a solution and also feel sorry for the inconvience and promise to be better 
''',
        input_variables=['context'] 


    )

    formatted_prompt=prompt.format(
        context=state['extracted_context']
    )

    complaint_llm=llm.with_structured_output(complaint_Schema)
    result=complaint_llm.invoke(formatted_prompt)

    return state

def review_agent(state:customer_state)->customer_state:
    prompt=PromptTemplate(
        template=''' 
                  you are a review agent analyze the {context} and extract the sentiment of the review and also generate a review summary.
''',
           input_variables=['context']

    )

    formatted_prompt=prompt.format(
        context=state['extracted_context']
    )

    review_llm=llm.with_structured_output(review_schema)
    result=llm.invoke(formatted_prompt)

    return state

def route_problem(state: customer_state) -> Literal[
    "refund",
    "return",
    "complaints",
    "review",
    "reorder"
]:
    return state["problem"]






    
