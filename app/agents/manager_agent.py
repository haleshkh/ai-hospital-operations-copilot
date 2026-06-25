from app.llm.gemini import llm


def route_request(user_query: str):

    prompt = f"""
You are an AI Hospital Manager Agent.

Your job is to select ONLY ONE agent.

Available Agents:

patient
- Register patient
- Update patient
- View patient details

appointment
- Book appointment
- Cancel appointment
- View appointments

rag
- Blood report
- Medical report
- Prescription
- Lab report
- Medicine
- Diagnosis
- PDF question answering

risk
- Risk prediction
- Disease risk
- Health risk
- Risk assessment
- High risk patient

Rules:
1. Return ONLY one word.
2. Choose ONLY from:
patient
appointment
rag
risk
3. Do NOT explain.

User Query:
{user_query}
"""

    response = llm.invoke(prompt)

    return response.content.strip().lower()