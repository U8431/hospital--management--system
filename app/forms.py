from flask_wtf import FlaskForm
from wtforms import (
    StringField, IntegerField, SelectField, BooleanField,
    DateField, TimeField, FloatField, TextAreaField
)
from wtforms.validators import DataRequired, NumberRange, Optional, Length


class PatientForm(FlaskForm):
    name = StringField("Full Name", validators=[DataRequired(), Length(max=120)])
    age = IntegerField("Age", validators=[DataRequired(), NumberRange(min=0, max=130)])
    gender = SelectField(
        "Gender", choices=[("Male", "Male"), ("Female", "Female"), ("Other", "Other")],
        validators=[DataRequired()]
    )
    phone = StringField("Phone Number", validators=[DataRequired(), Length(max=20)])
    address = StringField("Address", validators=[Optional(), Length(max=200)])
    blood_group = SelectField(
        "Blood Group",
        choices=[
            ("", "-- Select --"), ("A+", "A+"), ("A-", "A-"), ("B+", "B+"), ("B-", "B-"),
            ("AB+", "AB+"), ("AB-", "AB-"), ("O+", "O+"), ("O-", "O-")
        ],
        validators=[Optional()]
    )
    admitted = BooleanField("Currently Admitted")


class DoctorForm(FlaskForm):
    name = StringField("Full Name", validators=[DataRequired(), Length(max=120)])
    specialization = StringField("Specialization", validators=[DataRequired(), Length(max=100)])
    phone = StringField("Phone Number", validators=[DataRequired(), Length(max=20)])
    email = StringField("Email", validators=[Optional(), Length(max=120)])
    available = BooleanField("Available", default=True)


class AppointmentForm(FlaskForm):
    patient_id = SelectField("Patient", coerce=int, validators=[DataRequired()])
    doctor_id = SelectField("Doctor", coerce=int, validators=[DataRequired()])
    date = DateField("Date", validators=[DataRequired()])
    time = TimeField("Time", validators=[DataRequired()])
    reason = TextAreaField("Reason for Visit", validators=[Optional(), Length(max=200)])
    status = SelectField(
        "Status",
        choices=[("Scheduled", "Scheduled"), ("Completed", "Completed"), ("Cancelled", "Cancelled")],
        validators=[DataRequired()]
    )


class BillForm(FlaskForm):
    patient_id = SelectField("Patient", coerce=int, validators=[DataRequired()])
    description = StringField("Description", validators=[DataRequired(), Length(max=200)])
    amount = FloatField("Amount", validators=[DataRequired(), NumberRange(min=0)])
    paid = BooleanField("Paid")
