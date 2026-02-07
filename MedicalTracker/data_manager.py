import json
import os
import uuid
from datetime import datetime
from typing import List, Dict, Optional, Any, Union
from models import User, Patient, MedicalRecord, Appointment
from werkzeug.security import generate_password_hash, check_password_hash

# File paths for data storage
DATA_DIR = "data"
USERS_FILE = os.path.join(DATA_DIR, "users.json")
PATIENTS_FILE = os.path.join(DATA_DIR, "patients.json")
RECORDS_FILE = os.path.join(DATA_DIR, "medical_records.json")
APPOINTMENTS_FILE = os.path.join(DATA_DIR, "appointments.json")

# Ensure data directory exists
os.makedirs(DATA_DIR, exist_ok=True)

# Helper functions for data operations
def load_data(file_path: str) -> List[Dict]:
    try:
        with open(file_path, 'r') as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return []

def save_data(file_path: str, data: List[Dict]) -> None:
    with open(file_path, 'w') as f:
        json.dump(data, f, indent=2)

# Initialize data files if they don't exist
def init_data_files():
    if not os.path.exists(USERS_FILE):
        # Create default admin user
        admin_user = {
            "id": str(uuid.uuid4()),
            "username": "admin",
            "email": "admin@adelekemc.edu.ng",
            "password_hash": generate_password_hash("admin123"),
            "full_name": "System Administrator",
            "role": "admin"
        }
        save_data(USERS_FILE, [admin_user])
    
    if not os.path.exists(PATIENTS_FILE):
        save_data(PATIENTS_FILE, [])
    
    if not os.path.exists(RECORDS_FILE):
        save_data(RECORDS_FILE, [])
    
    if not os.path.exists(APPOINTMENTS_FILE):
        save_data(APPOINTMENTS_FILE, [])

# Initialize data files on import
init_data_files()

# User management functions
def get_user_by_username(username: str) -> Optional[User]:
    users = load_data(USERS_FILE)
    for user_data in users:
        if user_data.get('username') == username:
            return User(**user_data)
    return None

def get_user_by_id(user_id: str) -> Optional[User]:
    users = load_data(USERS_FILE)
    for user_data in users:
        if user_data.get('id') == user_id:
            return User(**user_data)
    return None

def authenticate_user(username: str, password: str) -> Optional[User]:
    user = get_user_by_username(username)
    if user and check_password_hash(user.password_hash, password):
        return user
    return None

# Patient management functions
def get_all_patients() -> List[Patient]:
    patients_data = load_data(PATIENTS_FILE)
    return [Patient(**p) for p in patients_data]

def get_patient_by_id(patient_id: str) -> Optional[Patient]:
    patients = load_data(PATIENTS_FILE)
    for patient_data in patients:
        if patient_data.get('id') == patient_id:
            return Patient(**patient_data)
    return None

def add_patient(patient_data: Dict) -> Patient:
    patients = load_data(PATIENTS_FILE)
    
    # Generate ID and set registration date
    patient_data['id'] = str(uuid.uuid4())
    patient_data['registration_date'] = datetime.now().strftime('%Y-%m-%d')
    patient_data['medical_history'] = []
    
    # Add new patient
    patients.append(patient_data)
    save_data(PATIENTS_FILE, patients)
    
    return Patient(**patient_data)

def update_patient(patient_id: str, updated_data: Dict) -> Optional[Patient]:
    patients = load_data(PATIENTS_FILE)
    
    for i, patient in enumerate(patients):
        if patient.get('id') == patient_id:
            # Preserve id and registration date
            updated_data['id'] = patient_id
            updated_data['registration_date'] = patient.get('registration_date')
            updated_data['medical_history'] = patient.get('medical_history', [])
            
            patients[i] = updated_data
            save_data(PATIENTS_FILE, patients)
            return Patient(**updated_data)
    
    return None

def search_patients(query: str, search_type: str) -> List[Patient]:
    patients = load_data(PATIENTS_FILE)
    results = []
    
    query = query.lower()
    for patient in patients:
        if search_type == 'patient_name' and query in patient.get('full_name', '').lower():
            results.append(Patient(**patient))
        elif search_type == 'patient_id' and query in patient.get('id', '').lower():
            results.append(Patient(**patient))
        elif search_type == 'phone' and query in patient.get('phone', '').lower():
            results.append(Patient(**patient))
        elif search_type == 'email' and query in patient.get('email', '').lower():
            results.append(Patient(**patient))
    
    return results

# Medical record functions
def get_patient_records(patient_id: str) -> List[MedicalRecord]:
    records = load_data(RECORDS_FILE)
    patient_records = [MedicalRecord(**r) for r in records if r.get('patient_id') == patient_id]
    return sorted(patient_records, key=lambda x: x.date, reverse=True)  # Sort by date, newest first

def get_record_by_id(record_id: str) -> Optional[MedicalRecord]:
    records = load_data(RECORDS_FILE)
    for record_data in records:
        if record_data.get('id') == record_id:
            return MedicalRecord(**record_data)
    return None

def add_medical_record(record_data: Dict) -> MedicalRecord:
    records = load_data(RECORDS_FILE)
    
    # Generate ID
    record_data['id'] = str(uuid.uuid4())
    
    # Add record
    records.append(record_data)
    save_data(RECORDS_FILE, records)
    
    # Update patient's medical history summary
    patients = load_data(PATIENTS_FILE)
    for i, patient in enumerate(patients):
        if patient.get('id') == record_data.get('patient_id'):
            history_entry = {
                'date': record_data.get('date'),
                'diagnosis': record_data.get('diagnosis'),
                'doctor': record_data.get('doctor'),
                'record_id': record_data.get('id')
            }
            
            if 'medical_history' not in patient:
                patient['medical_history'] = []
                
            patient['medical_history'].append(history_entry)
            patients[i] = patient
            save_data(PATIENTS_FILE, patients)
            break
    
    return MedicalRecord(**record_data)

# Appointment functions
def get_all_appointments() -> List[Appointment]:
    appointments_data = load_data(APPOINTMENTS_FILE)
    return [Appointment(**a) for a in appointments_data]

def get_patient_appointments(patient_id: str) -> List[Appointment]:
    appointments = load_data(APPOINTMENTS_FILE)
    patient_appointments = [Appointment(**a) for a in appointments if a.get('patient_id') == patient_id]
    return sorted(patient_appointments, key=lambda x: x.date)  # Sort by date

def get_appointment_by_id(appointment_id: str) -> Optional[Appointment]:
    appointments = load_data(APPOINTMENTS_FILE)
    for appt_data in appointments:
        if appt_data.get('id') == appointment_id:
            return Appointment(**appt_data)
    return None

def add_appointment(appointment_data: Dict) -> Appointment:
    appointments = load_data(APPOINTMENTS_FILE)
    
    # Generate ID
    appointment_data['id'] = str(uuid.uuid4())
    appointment_data['status'] = 'Scheduled'
    
    # Add appointment
    appointments.append(appointment_data)
    save_data(APPOINTMENTS_FILE, appointments)
    
    return Appointment(**appointment_data)

def update_appointment_status(appointment_id: str, status: str) -> Optional[Appointment]:
    appointments = load_data(APPOINTMENTS_FILE)
    
    for i, appointment in enumerate(appointments):
        if appointment.get('id') == appointment_id:
            appointment['status'] = status
            appointments[i] = appointment
            save_data(APPOINTMENTS_FILE, appointments)
            return Appointment(**appointment)
    
    return None

# Reporting functions
def get_appointment_stats() -> Dict:
    appointments = load_data(APPOINTMENTS_FILE)
    
    total = len(appointments)
    scheduled = len([a for a in appointments if a.get('status') == 'Scheduled'])
    completed = len([a for a in appointments if a.get('status') == 'Completed'])
    cancelled = len([a for a in appointments if a.get('status') == 'Cancelled'])
    
    return {
        'total': total,
        'scheduled': scheduled,
        'completed': completed,
        'cancelled': cancelled
    }

def get_patient_stats() -> Dict:
    patients = load_data(PATIENTS_FILE)
    records = load_data(RECORDS_FILE)
    
    total_patients = len(patients)
    
    # Calculate gender distribution
    male_count = len([p for p in patients if p.get('gender') == 'male'])
    female_count = len([p for p in patients if p.get('gender') == 'female'])
    other_count = total_patients - male_count - female_count
    
    # Calculate records per patient
    records_count = len(records)
    avg_records = records_count / total_patients if total_patients > 0 else 0
    
    return {
        'total_patients': total_patients,
        'male_count': male_count,
        'female_count': female_count,
        'other_count': other_count,
        'total_records': records_count,
        'avg_records_per_patient': round(avg_records, 2)
    }
