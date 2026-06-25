from app.agents.manager_agent import route_request

queries = [
    "Create a new patient named Rahul",
    "Book an appointment for tomorrow",
    "What medicine was prescribed?",
    "Check patient risk"
]

for query in queries:

    print("Query:", query)
    print("Agent:", route_request(query))
    print("-" * 40)