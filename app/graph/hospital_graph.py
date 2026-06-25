from langgraph.graph import StateGraph, END

from app.graph.state import HospitalState
from app.agents.manager_agent import route_request
from app.agents.patient_agent import get_all_patients
from app.agents.rag_agent import rag_agent


def manager_node(state: HospitalState):

    state["route"] = route_request(state["query"])

    return state


def patient_node(state: HospitalState):

    patients = get_all_patients()

    state["response"] = str(patients)

    return state


graph = StateGraph(HospitalState)

graph.add_node("manager", manager_node)
graph.add_node("patient", patient_node)
graph.add_node("rag", rag_agent)

graph.set_entry_point("manager")


def router(state: HospitalState):

    if state["route"] == "patient":
        return "patient"

    elif state["route"] == "rag":
        return "rag"

    return END


graph.add_conditional_edges(
    "manager",
    router,
    {
        "patient": "patient",
        "rag": "rag",
        END: END
    }
)

graph.add_edge("patient", END)
graph.add_edge("rag", END)

hospital_graph = graph.compile()