from flask_login import UserMixin
from dataclasses import dataclass
from datetime import datetime
from typing import List, Dict, Optional


@dataclass
class User(UserMixin):
    id: str
    username: str
    email: str
    password_hash: str
    full_name: str
    role: str
    
    def get_id(self):
        return self.id


@dataclass
class Patient:
    id: str
    full_name: str
    gender: str
    date_of_birth: str
    blood_group: str
    address: str
    phone: str
    email: str
    emergency_contact: str
    emergency_phone: str
    registration_date: str
    medical_history: List[Dict]


@dataclass
class MedicalRecord:
    id: str
    patient_id: str
    date: str
    doctor: str
    diagnosis: str
    symptoms: str
    treatment: str
    prescription: str
    notes: str
    follow_up_date: Optional[str] = None


@dataclass
class Appointment:
    id: str
    patient_id: str
    patient_name: str
    doctor: str
    department: str
    date: str
    time: str
    purpose: str
    status: str  # Scheduled, Completed, Cancelled
    notes: Optional[str] = None
