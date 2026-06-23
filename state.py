from typing import TypedDict,Literal

class customer_state(TypedDict):

   
    user_query:str
    classifier:list
    reorder:str
    return_reason:str
    refund:str
    complaints:str
    review:str

    problem:str

    refund_reason:str
    refund_summary:str
    sentiment:Literal[
        'positive',
        'neutral',
        'negative',
    ]
    review_summary:str
    complaint:str
    highlight:str
    return_reason:str
    return_time:str

    extracted_context:str
    


    