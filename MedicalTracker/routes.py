from flask import render_template, request, redirect, url_for, flash, session, abort
from flask_login import login_user, logout_user, login_required, current_user
from app import app
from forms import (
    LoginForm, PatientRegistrationForm, MedicalRecordForm, 
    AppointmentForm, SearchForm
)
from data_manager import (
    authenticate_user, get_all_patients, get_patient_by_id, add_patient, 
    update_patient, search_patients, get_patient_records, add_medical_record, 
    get_record_by_id, get_all_appointments, get_patient_appointments,
    add_appointment, update_appointment_status, get_appointment_by_id,
    get_appointment_stats, get_patient_stats
)
from utils import (
    generate_id, format_date, calculate_age, get_today_date,
    get_upcoming_appointments, get_departments
)

# Authentication routes
@app.route('/login', methods=['GET', 'POST'])
def login():
    form = LoginForm()
    if form.validate_on_submit():
        user = authenticate_user(form.username.data, form.password.data)
        if user:
            login_user(user)
            next_page = request.args.get('next')
            flash('Login successful!', 'success')
            return redirect(next_page or url_for('dashboard'))
        else:
            flash('Invalid username or password', 'danger')
    return render_template('login.html', form=form, title='Login')

@app.route('/logout')
@login_required
def logout():
    logout_user()
    flash('You have been logged out', 'info')
    return redirect(url_for('login'))

# Dashboard route
@app.route('/')
@login_required
def dashboard():
    # Get statistics for dashboard
    patient_count = len(get_all_patients())
    appointment_stats = get_appointment_stats()
    upcoming_appointments = get_upcoming_appointments(get_all_appointments())
    
    return render_template(
        'dashboard.html', 
        title='Dashboard',
        patient_count=patient_count,
        appointment_stats=appointment_stats,
        upcoming_appointments=upcoming_appointments
    )

# Patient routes
@app.route('/patients')
@login_required
def patients_list():
    patients = get_all_patients()
    return render_template('patients/index.html', title='Patients', patients=patients)

@app.route('/patients/register', methods=['GET', 'POST'])
@login_required
def register_patient():
    form = PatientRegistrationForm()
    if form.validate_on_submit():
        patient_data = {
            'full_name': form.full_name.data,
            'gender': form.gender.data,
            'date_of_birth': form.date_of_birth.data,
            'blood_group': form.blood_group.data,
            'address': form.address.data,
            'phone': form.phone.data,
            'email': form.email.data,
            'emergency_contact': form.emergency_contact.data,
            'emergency_phone': form.emergency_phone.data
        }
        patient = add_patient(patient_data)
        flash(f'Patient {patient.full_name} registered successfully!', 'success')
        return redirect(url_for('view_patient', patient_id=patient.id))
    
    return render_template('patients/register.html', title='Register Patient', form=form)

@app.route('/patients/<patient_id>')
@login_required
def view_patient(patient_id):
    patient = get_patient_by_id(patient_id)
    if not patient:
        flash('Patient not found', 'danger')
        return redirect(url_for('patients_list'))
    
    age = calculate_age(patient.date_of_birth)
    medical_records = get_patient_records(patient_id)
    appointments = get_patient_appointments(patient_id)
    
    return render_template(
        'patients/view.html', 
        title=f'Patient: {patient.full_name}',
        patient=patient,
        age=age,
        medical_records=medical_records,
        appointments=appointments
    )

@app.route('/patients/<patient_id>/edit', methods=['GET', 'POST'])
@login_required
def edit_patient(patient_id):
    patient = get_patient_by_id(patient_id)
    if not patient:
        flash('Patient not found', 'danger')
        return redirect(url_for('patients_list'))
    
    form = PatientRegistrationForm()
    
    if request.method == 'GET':
        # Populate form with existing data
        form.full_name.data = patient.full_name
        form.gender.data = patient.gender
        form.date_of_birth.data = patient.date_of_birth
        form.blood_group.data = patient.blood_group
        form.address.data = patient.address
        form.phone.data = patient.phone
        form.email.data = patient.email
        form.emergency_contact.data = patient.emergency_contact
        form.emergency_phone.data = patient.emergency_phone
    
    if form.validate_on_submit():
        patient_data = {
            'full_name': form.full_name.data,
            'gender': form.gender.data,
            'date_of_birth': form.date_of_birth.data,
            'blood_group': form.blood_group.data,
            'address': form.address.data,
            'phone': form.phone.data,
            'email': form.email.data,
            'emergency_contact': form.emergency_contact.data,
            'emergency_phone': form.emergency_phone.data
        }
        update_patient(patient_id, patient_data)
        flash('Patient information updated successfully', 'success')
        return redirect(url_for('view_patient', patient_id=patient_id))
    
    return render_template('patients/edit.html', title='Edit Patient', form=form, patient=patient)

# Medical records routes
@app.route('/records')
@login_required
def records_list():
    patients = get_all_patients()
    return render_template('records/index.html', title='Medical Records', patients=patients)

@app.route('/patients/<patient_id>/records/add', methods=['GET', 'POST'])
@login_required
def add_record(patient_id):
    patient = get_patient_by_id(patient_id)
    if not patient:
        flash('Patient not found', 'danger')
        return redirect(url_for('patients_list'))
    
    form = MedicalRecordForm()
    form.patient_id.data = patient_id
    form.date.data = get_today_date()
    
    if form.validate_on_submit():
        record_data = {
            'patient_id': form.patient_id.data,
            'date': form.date.data,
            'doctor': form.doctor.data,
            'symptoms': form.symptoms.data,
            'diagnosis': form.diagnosis.data,
            'treatment': form.treatment.data,
            'prescription': form.prescription.data,
            'notes': form.notes.data,
            'follow_up_date': form.follow_up_date.data
        }
        record = add_medical_record(record_data)
        flash('Medical record added successfully', 'success')
        return redirect(url_for('view_patient', patient_id=patient_id))
    
    return render_template(
        'records/add.html',
        title='Add Medical Record',
        form=form,
        patient=patient
    )

@app.route('/records/<record_id>')
@login_required
def view_record(record_id):
    record = get_record_by_id(record_id)
    if not record:
        flash('Record not found', 'danger')
        return redirect(url_for('records_list'))
    
    patient = get_patient_by_id(record.patient_id)
    
    return render_template(
        'records/view.html',
        title='View Medical Record',
        record=record,
        patient=patient
    )

# Appointment routes
@app.route('/appointments')
@login_required
def appointments_list():
    appointments = get_all_appointments()
    return render_template('appointments/index.html', title='Appointments', appointments=appointments)

@app.route('/appointments/schedule', methods=['GET', 'POST'])
@login_required
def schedule_appointment():
    form = AppointmentForm()
    patient_id = request.args.get('patient_id')
    
    if patient_id:
        patient = get_patient_by_id(patient_id)
        if patient:
            form.patient_id.data = patient.id
            form.patient_name.data = patient.full_name
    
    if form.validate_on_submit():
        appointment_data = {
            'patient_id': form.patient_id.data,
            'patient_name': form.patient_name.data,
            'doctor': form.doctor.data,
            'department': form.department.data,
            'date': form.date.data,
            'time': form.time.data,
            'purpose': form.purpose.data,
            'notes': form.notes.data
        }
        appointment = add_appointment(appointment_data)
        flash('Appointment scheduled successfully', 'success')
        
        if form.patient_id.data:
            return redirect(url_for('view_patient', patient_id=form.patient_id.data))
        else:
            return redirect(url_for('appointments_list'))
    
    return render_template(
        'appointments/schedule.html',
        title='Schedule Appointment',
        form=form,
        departments=get_departments()
    )

@app.route('/appointments/<appointment_id>')
@login_required
def view_appointment(appointment_id):
    appointment = get_appointment_by_id(appointment_id)
    if not appointment:
        flash('Appointment not found', 'danger')
        return redirect(url_for('appointments_list'))
    
    return render_template(
        'appointments/view.html',
        title='View Appointment',
        appointment=appointment
    )

@app.route('/appointments/<appointment_id>/status/<status>', methods=['POST'])
@login_required
def update_appointment(appointment_id, status):
    if status not in ['Scheduled', 'Completed', 'Cancelled']:
        flash('Invalid status', 'danger')
        return redirect(url_for('appointments_list'))
    
    appointment = update_appointment_status(appointment_id, status)
    if appointment:
        flash(f'Appointment marked as {status}', 'success')
    else:
        flash('Appointment not found', 'danger')
    
    return redirect(url_for('appointments_list'))

# Search route
@app.route('/search', methods=['GET', 'POST'])
@login_required
def search():
    form = SearchForm()
    results = []
    
    if form.validate_on_submit() or (request.args.get('query') and request.args.get('search_type')):
        query = form.query.data or request.args.get('query')
        search_type = form.search_type.data or request.args.get('search_type')
        
        results = search_patients(query, search_type)
    
    return render_template('search.html', title='Search', form=form, results=results)

# Reports route
@app.route('/reports')
@login_required
def reports():
    from datetime import datetime
    patient_stats = get_patient_stats()
    appointment_stats = get_appointment_stats()
    
    return render_template(
        'reports/index.html',
        title='Reports',
        patient_stats=patient_stats,
        appointment_stats=appointment_stats,
        now=datetime.now()
    )
