from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField, SelectField, TextAreaField, DateField, TimeField, HiddenField
from wtforms.validators import DataRequired, Email, Length, EqualTo, Optional


class LoginForm(FlaskForm):
    username = StringField('Username', validators=[DataRequired()])
    password = PasswordField('Password', validators=[DataRequired()])
    submit = SubmitField('Login')


class PatientRegistrationForm(FlaskForm):
    full_name = StringField('Full Name', validators=[DataRequired(), Length(min=2, max=100)])
    gender = SelectField('Gender', choices=[('male', 'Male'), ('female', 'Female'), ('other', 'Other')], validators=[DataRequired()])
    date_of_birth = StringField('Date of Birth', validators=[DataRequired()])
    blood_group = SelectField('Blood Group', choices=[
        ('A+', 'A+'), ('A-', 'A-'), 
        ('B+', 'B+'), ('B-', 'B-'),
        ('AB+', 'AB+'), ('AB-', 'AB-'),
        ('O+', 'O+'), ('O-', 'O-'),
        ('unknown', 'Unknown')
    ])
    address = TextAreaField('Address', validators=[DataRequired()])
    phone = StringField('Phone Number', validators=[DataRequired()])
    email = StringField('Email', validators=[Optional(), Email()])
    emergency_contact = StringField('Emergency Contact Name', validators=[DataRequired()])
    emergency_phone = StringField('Emergency Contact Phone', validators=[DataRequired()])
    submit = SubmitField('Register Patient')


class MedicalRecordForm(FlaskForm):
    patient_id = HiddenField('Patient ID', validators=[DataRequired()])
    date = StringField('Date', validators=[DataRequired()])
    doctor = StringField('Doctor', validators=[DataRequired()])
    symptoms = TextAreaField('Symptoms', validators=[DataRequired()])
    diagnosis = TextAreaField('Diagnosis', validators=[DataRequired()])
    treatment = TextAreaField('Treatment', validators=[DataRequired()])
    prescription = TextAreaField('Prescription', validators=[DataRequired()])
    notes = TextAreaField('Notes', validators=[Optional()])
    follow_up_date = StringField('Follow-up Date', validators=[Optional()])
    submit = SubmitField('Save Record')


class AppointmentForm(FlaskForm):
    patient_id = HiddenField('Patient ID')
    patient_name = StringField('Patient Name', validators=[DataRequired()])
    doctor = StringField('Doctor', validators=[DataRequired()])
    department = SelectField('Department', choices=[
        ('general', 'General Practice'),
        ('cardiology', 'Cardiology'),
        ('pediatrics', 'Pediatrics'),
        ('gynecology', 'Gynecology'),
        ('orthopedics', 'Orthopedics'),
        ('neurology', 'Neurology'),
        ('dermatology', 'Dermatology'),
        ('ophthalmology', 'Ophthalmology'),
        ('dentistry', 'Dentistry'),
        ('ent', 'ENT'),
        ('psychiatry', 'Psychiatry')
    ], validators=[DataRequired()])
    date = StringField('Date', validators=[DataRequired()])
    time = StringField('Time', validators=[DataRequired()])
    purpose = TextAreaField('Purpose', validators=[DataRequired()])
    notes = TextAreaField('Additional Notes', validators=[Optional()])
    submit = SubmitField('Schedule Appointment')


class SearchForm(FlaskForm):
    query = StringField('Search', validators=[DataRequired()])
    search_type = SelectField('Search By', choices=[
        ('patient_name', 'Patient Name'),
        ('patient_id', 'Patient ID'),
        ('phone', 'Phone Number'),
        ('email', 'Email')
    ])
    submit = SubmitField('Search')
