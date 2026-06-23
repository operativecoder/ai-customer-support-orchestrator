from langgraph.graph import StateGraph,START,END
from IPython.display import Image

graph=StateGraph(customer_state)

graph.add_node("user_query",user_query)
graph.add_node("classifier",classifier)
graph.add_node('return_agent',return_agent)
graph.add_node('refund_agent',refund_agent)
graph.add_node('complaints_agent',complaints_agent)
graph.add_node('review_agent',review_agent)


graph.add_edge(START,'user_query')
graph.add_edge('user_query','classifier')
graph.add_conditional_edges('classifier',route_problem,
                            
                            {
        "refund": "refund_agent",
        "return": "return_agent",
        "complaints": "complaints_agent",
        "review": "review_agent",
        
    }
)

graph.add_edge('return_agent',END)
graph.add_edge('refund_agent',END)
graph.add_edge('complaints_agent',END)
graph.add_edge('review_agent',END)



workflow=graph.compile()
workflow
