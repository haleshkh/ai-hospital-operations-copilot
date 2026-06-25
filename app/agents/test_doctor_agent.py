from app.agents.doctor_agent import get_all_doctors

doctors = get_all_doctors()

for doctor in doctors:

    print("Doctor ID:", doctor.doctor_id)
    print("Name:", doctor.name)
    print("Specialization:", doctor.specialization)
    print("Phone:", doctor.phone)

    print("-" * 40)