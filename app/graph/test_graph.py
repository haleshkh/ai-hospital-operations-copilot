from app.graph.hospital_graph import hospital_graph

result = hospital_graph.invoke(
    {
        "query": "Show all patients",
        "route": "",
        "response": ""
    }
)

print(result)

from app.graph.hospital_graph import hospital_graph

result = hospital_graph.invoke(
    {
        "query": "What medicine was prescribed?",
        "route": "",
        "response": ""
    }
)

print(result["response"])