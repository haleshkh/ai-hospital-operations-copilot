from app.agents.patient_agent import get_all_patients

patients = get_all_patients()

for patient in patients:

    print(patient.patient_id)
    print(patient.name)
    print(patient.age)
    print(patient.gender)
    print(patient.phone)

    print("-" * 30)