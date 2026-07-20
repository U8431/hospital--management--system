from datetime import datetime

from flask import Blueprint, render_template, redirect, url_for, request, flash

from app import db
from app.models import Patient, Doctor, Appointment, Bill
from app.forms import PatientForm, DoctorForm, AppointmentForm, BillForm

main_bp = Blueprint("main", __name__)


# ---------- Dashboard ----------

@main_bp.route("/")
def dashboard():
    stats = {
        "patients": Patient.query.count(),
        "doctors": Doctor.query.count(),
        "appointments": Appointment.query.filter_by(status="Scheduled").count(),
        "unpaid_bills": Bill.query.filter_by(paid=False).count(),
    }
    recent_appointments = (
        Appointment.query.order_by(Appointment.date.desc()).limit(5).all()
    )
    return render_template("dashboard.html", stats=stats, recent_appointments=recent_appointments)


# ---------- Patients ----------

@main_bp.route("/patients")
def patient_list():
    query = request.args.get("q", "").strip()
    patients_query = Patient.query
    if query:
        patients_query = patients_query.filter(Patient.name.ilike(f"%{query}%"))
    patients = patients_query.order_by(Patient.name).all()
    return render_template("patients/list.html", patients=patients, query=query)


@main_bp.route("/patients/add", methods=["GET", "POST"])
def patient_add():
    form = PatientForm()
    if form.validate_on_submit():
        patient = Patient(
            name=form.name.data,
            age=form.age.data,
            gender=form.gender.data,
            phone=form.phone.data,
            address=form.address.data,
            blood_group=form.blood_group.data,
            admitted=form.admitted.data,
        )
        db.session.add(patient)
        db.session.commit()
        flash(f"Patient '{patient.name}' registered successfully.", "success")
        return redirect(url_for("main.patient_list"))
    return render_template("patients/form.html", form=form, title="Register Patient")


@main_bp.route("/patients/<int:patient_id>")
def patient_detail(patient_id):
    patient = Patient.query.get_or_404(patient_id)
    return render_template("patients/detail.html", patient=patient)


@main_bp.route("/patients/<int:patient_id>/edit", methods=["GET", "POST"])
def patient_edit(patient_id):
    patient = Patient.query.get_or_404(patient_id)
    form = PatientForm(obj=patient)
    if form.validate_on_submit():
        form.populate_obj(patient)
        db.session.commit()
        flash(f"Patient '{patient.name}' updated.", "success")
        return redirect(url_for("main.patient_detail", patient_id=patient.id))
    return render_template("patients/form.html", form=form, title="Edit Patient")


@main_bp.route("/patients/<int:patient_id>/delete", methods=["POST"])
def patient_delete(patient_id):
    patient = Patient.query.get_or_404(patient_id)
    db.session.delete(patient)
    db.session.commit()
    flash(f"Patient '{patient.name}' removed.", "info")
    return redirect(url_for("main.patient_list"))


# ---------- Doctors ----------

@main_bp.route("/doctors")
def doctor_list():
    doctors = Doctor.query.order_by(Doctor.name).all()
    return render_template("doctors/list.html", doctors=doctors)


@main_bp.route("/doctors/add", methods=["GET", "POST"])
def doctor_add():
    form = DoctorForm()
    if form.validate_on_submit():
        doctor = Doctor(
            name=form.name.data,
            specialization=form.specialization.data,
            phone=form.phone.data,
            email=form.email.data,
            available=form.available.data,
        )
        db.session.add(doctor)
        db.session.commit()
        flash(f"Dr. {doctor.name} added successfully.", "success")
        return redirect(url_for("main.doctor_list"))
    return render_template("doctors/form.html", form=form, title="Add Doctor")


@main_bp.route("/doctors/<int:doctor_id>/edit", methods=["GET", "POST"])
def doctor_edit(doctor_id):
    doctor = Doctor.query.get_or_404(doctor_id)
    form = DoctorForm(obj=doctor)
    if form.validate_on_submit():
        form.populate_obj(doctor)
        db.session.commit()
        flash(f"Dr. {doctor.name} updated.", "success")
        return redirect(url_for("main.doctor_list"))
    return render_template("doctors/form.html", form=form, title="Edit Doctor")


@main_bp.route("/doctors/<int:doctor_id>/delete", methods=["POST"])
def doctor_delete(doctor_id):
    doctor = Doctor.query.get_or_404(doctor_id)
    db.session.delete(doctor)
    db.session.commit()
    flash(f"Dr. {doctor.name} removed.", "info")
    return redirect(url_for("main.doctor_list"))


# ---------- Appointments ----------

@main_bp.route("/appointments")
def appointment_list():
    appointments = Appointment.query.order_by(Appointment.date.desc(), Appointment.time).all()
    return render_template("appointments/list.html", appointments=appointments)


@main_bp.route("/appointments/add", methods=["GET", "POST"])
def appointment_add():
    form = AppointmentForm()
    form.patient_id.choices = [(p.id, p.name) for p in Patient.query.order_by(Patient.name)]
    form.doctor_id.choices = [(d.id, f"Dr. {d.name} ({d.specialization})") for d in Doctor.query.order_by(Doctor.name)]

    if not form.patient_id.choices:
        flash("Please register a patient before booking an appointment.", "warning")
        return redirect(url_for("main.patient_add"))
    if not form.doctor_id.choices:
        flash("Please add a doctor before booking an appointment.", "warning")
        return redirect(url_for("main.doctor_add"))

    if form.validate_on_submit():
        appointment = Appointment(
            patient_id=form.patient_id.data,
            doctor_id=form.doctor_id.data,
            date=form.date.data,
            time=form.time.data,
            reason=form.reason.data,
            status=form.status.data,
        )
        db.session.add(appointment)
        db.session.commit()
        flash("Appointment booked successfully.", "success")
        return redirect(url_for("main.appointment_list"))
    return render_template("appointments/form.html", form=form, title="Book Appointment")


@main_bp.route("/appointments/<int:appointment_id>/edit", methods=["GET", "POST"])
def appointment_edit(appointment_id):
    appointment = Appointment.query.get_or_404(appointment_id)
    form = AppointmentForm(obj=appointment)
    form.patient_id.choices = [(p.id, p.name) for p in Patient.query.order_by(Patient.name)]
    form.doctor_id.choices = [(d.id, f"Dr. {d.name} ({d.specialization})") for d in Doctor.query.order_by(Doctor.name)]

    if form.validate_on_submit():
        form.populate_obj(appointment)
        db.session.commit()
        flash("Appointment updated.", "success")
        return redirect(url_for("main.appointment_list"))
    return render_template("appointments/form.html", form=form, title="Edit Appointment")


@main_bp.route("/appointments/<int:appointment_id>/delete", methods=["POST"])
def appointment_delete(appointment_id):
    appointment = Appointment.query.get_or_404(appointment_id)
    db.session.delete(appointment)
    db.session.commit()
    flash("Appointment cancelled/removed.", "info")
    return redirect(url_for("main.appointment_list"))


# ---------- Billing ----------

@main_bp.route("/billing")
def bill_list():
    bills = Bill.query.order_by(Bill.date.desc()).all()
    total_unpaid = sum(b.amount for b in bills if not b.paid)
    return render_template("billing/list.html", bills=bills, total_unpaid=total_unpaid)


@main_bp.route("/billing/add", methods=["GET", "POST"])
def bill_add():
    form = BillForm()
    form.patient_id.choices = [(p.id, p.name) for p in Patient.query.order_by(Patient.name)]

    if not form.patient_id.choices:
        flash("Please register a patient before creating a bill.", "warning")
        return redirect(url_for("main.patient_add"))

    if form.validate_on_submit():
        bill = Bill(
            patient_id=form.patient_id.data,
            description=form.description.data,
            amount=form.amount.data,
            paid=form.paid.data,
        )
        db.session.add(bill)
        db.session.commit()
        flash("Bill created successfully.", "success")
        return redirect(url_for("main.bill_list"))
    return render_template("billing/form.html", form=form, title="Create Bill")


@main_bp.route("/billing/<int:bill_id>/toggle_paid", methods=["POST"])
def bill_toggle_paid(bill_id):
    bill = Bill.query.get_or_404(bill_id)
    bill.paid = not bill.paid
    db.session.commit()
    flash("Bill status updated.", "success")
    return redirect(url_for("main.bill_list"))


@main_bp.route("/billing/<int:bill_id>/delete", methods=["POST"])
def bill_delete(bill_id):
    bill = Bill.query.get_or_404(bill_id)
    db.session.delete(bill)
    db.session.commit()
    flash("Bill removed.", "info")
    return redirect(url_for("main.bill_list"))
