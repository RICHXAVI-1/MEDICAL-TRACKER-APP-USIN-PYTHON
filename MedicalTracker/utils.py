import uuid
from datetime import datetime, timedelta
from typing import List, Dict

def generate_id() -> str:
    """Generate a unique ID"""
    return str(uuid.uuid4())

def format_date(date_str: str) -> str:
    """Format date string to a consistent format"""
    try:
        date_obj = datetime.strptime(date_str, '%Y-%m-%d')
        return date_obj.strftime('%B %d, %Y')
    except ValueError:
        return date_str

def calculate_age(birth_date: str) -> int:
    """Calculate age from birth date"""
    try:
        birth_date = datetime.strptime(birth_date, '%Y-%m-%d')
        today = datetime.today()
        age = today.year - birth_date.year - ((today.month, today.day) < (birth_date.month, birth_date.day))
        return age
    except ValueError:
        return 0

def get_today_date() -> str:
    """Get today's date in YYYY-MM-DD format"""
    return datetime.today().strftime('%Y-%m-%d')

def get_upcoming_appointments(appointments: List[Dict], days: int = 7) -> List[Dict]:
    """Get appointments in the next X days"""
    today = datetime.today()
    end_date = today + timedelta(days=days)
    
    upcoming = []
    for appointment in appointments:
        try:
            appt_date = datetime.strptime(appointment.get('date'), '%Y-%m-%d')
            if today <= appt_date <= end_date and appointment.get('status') == 'Scheduled':
                upcoming.append(appointment)
        except ValueError:
            continue
    
    return upcoming

def get_departments() -> List[Dict]:
    """Get list of medical departments"""
    return [
        {'id': 'general', 'name': 'General Practice'},
        {'id': 'cardiology', 'name': 'Cardiology'},
        {'id': 'pediatrics', 'name': 'Pediatrics'},
        {'id': 'gynecology', 'name': 'Gynecology'},
        {'id': 'orthopedics', 'name': 'Orthopedics'},
        {'id': 'neurology', 'name': 'Neurology'},
        {'id': 'dermatology', 'name': 'Dermatology'},
        {'id': 'ophthalmology', 'name': 'Ophthalmology'},
        {'id': 'dentistry', 'name': 'Dentistry'},
        {'id': 'ent', 'name': 'ENT'},
        {'id': 'psychiatry', 'name': 'Psychiatry'}
    ]

def get_blood_groups() -> List[Dict]:
    """Get list of blood groups"""
    return [
        {'id': 'A+', 'name': 'A+'},
        {'id': 'A-', 'name': 'A-'},
        {'id': 'B+', 'name': 'B+'},
        {'id': 'B-', 'name': 'B-'},
        {'id': 'AB+', 'name': 'AB+'},
        {'id': 'AB-', 'name': 'AB-'},
        {'id': 'O+', 'name': 'O+'},
        {'id': 'O-', 'name': 'O-'},
        {'id': 'unknown', 'name': 'Unknown'}
    ]
