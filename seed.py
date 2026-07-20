"""Populate the database with sample data for demo purposes.

Run with: python seed.py
"""
from datetime import date, time, timedelta

from app import create_app, db
from app.models import Patient, Doctor, Appointment, Bill

app = create_app()

with app.app_context():
    db.drop_all()
    db.create_all()

    patients = [
        Patient(name="Aarav Sharma", age=34, gender="Male", phone="9876543210",
                address="MG Road, Mysuru", blood_group="O+", admitted=True),
        Patient(name="Priya Nair", age=27, gender="Female", phone="9876501234",
                address="Vontikoppal, Mysuru", blood_group="A+", admitted=False),
        Patient(name="Rohan Gupta", age=52, gender="Male", phone="9845012345",
                address="Jayalakshmipuram, Mysuru", blood_group="B-", admitted=True),
        Patient(name="Sneha Reddy", age=19, gender="Female", phone="9900123456",
                address="Saraswathipuram, Mysuru", blood_group="AB+", admitted=False),
    ]
    db.session.add_all(patients)

    doctors = [
        Doctor(name="Kavita Rao", specialization="Cardiology", phone="9880011223",
               email="k.rao@meridianhms.com", available=True),
        Doctor(name="Suresh Iyer", specialization="Orthopedics", phone="9880022334",
               email="s.iyer@meridianhms.com", available=True),
        Doctor(name="Meera Joshi", specialization="Pediatrics", phone="9880033445",
               email="m.joshi@meridianhms.com", available=False),
    ]
    db.session.add_all(doctors)
    db.session.commit()

    appointments = [
        Appointment(patient_id=patients[0].id, doctor_id=doctors[0].id,
                    date=date.today() + timedelta(days=1), time=time(10, 30),
                    reason="Chest pain follow-up", status="Scheduled"),
        Appointment(patient_id=patients[1].id, doctor_id=doctors[1].id,
                    date=date.today() + timedelta(days=2), time=time(14, 0),
                    reason="Knee pain evaluation", status="Scheduled"),
        Appointment(patient_id=patients[2].id, doctor_id=doctors[0].id,
                    date=date.today() - timedelta(days=3), time=time(9, 0),
                    reason="Routine checkup", status="Completed"),
        Appointment(patient_id=patients[3].id, doctor_id=doctors[2].id,
                    date=date.today() + timedelta(days=5), time=time(11, 15),
                    reason="Vaccination", status="Scheduled"),
    ]
    db.session.add_all(appointments)

    bills = [
        Bill(patient_id=patients[0].id, description="Room charges (3 days)", amount=9000.0, paid=False),
        Bill(patient_id=patients[0].id, description="Cardiology consultation", amount=1200.0, paid=True),
        Bill(patient_id=patients[2].id, description="Orthopedic X-ray", amount=1800.0, paid=False),
        Bill(patient_id=patients[1].id, description="General consultation", amount=600.0, paid=True),
    ]
    db.session.add_all(bills)

    db.session.commit()
    print("Database seeded with sample data.")
