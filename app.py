"""
Hospital Database Management System
Features: Booking automation, MySQL database, real-time dashboards, data analysis
"""

from flask import Flask, render_template, request, jsonify, redirect, url_for, flash, session
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime, timedelta
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import pandas as pd
import io
import base64
from werkzeug.security import generate_password_hash, check_password_hash
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'hospital-secret-key-2024')
app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DATABASE_URL', 'mysql+pymysql://user:password@localhost/hospital_db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# Database Models
class Patient(db.Model):
    __tablename__ = 'patients'
    id = db.Column(db.Integer, primary_key=True)
    first_name = db.Column(db.String(50), nullable=False)
    last_name = db.Column(db.String(50), nullable=False)
    date_of_birth = db.Column(db.Date, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    phone = db.Column(db.String(20), nullable=False)
    address = db.Column(db.Text)
    emergency_contact = db.Column(db.String(100))
    blood_type = db.Column(db.String(5))
    allergies = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    appointments = db.relationship('Appointment', backref='patient', lazy=True)
    medical_records = db.relationship('MedicalRecord', backref='patient', lazy=True)

class Doctor(db.Model):
    __tablename__ = 'doctors'
    id = db.Column(db.Integer, primary_key=True)
    first_name = db.Column(db.String(50), nullable=False)
    last_name = db.Column(db.String(50), nullable=False)
    specialization = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    phone = db.Column(db.String(20), nullable=False)
    license_number = db.Column(db.String(50), unique=True)
    years_experience = db.Column(db.Integer)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    appointments = db.relationship('Appointment', backref='doctor', lazy=True)

class Appointment(db.Model):
    __tablename__ = 'appointments'
    id = db.Column(db.Integer, primary_key=True)
    patient_id = db.Column(db.Integer, db.ForeignKey('patients.id'), nullable=False)
    doctor_id = db.Column(db.Integer, db.ForeignKey('doctors.id'), nullable=False)
    appointment_date = db.Column(db.DateTime, nullable=False)
    duration = db.Column(db.Integer, default=30)  # minutes
    status = db.Column(db.String(20), default='scheduled')  # scheduled, completed, cancelled
    notes = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

class MedicalRecord(db.Model):
    __tablename__ = 'medical_records'
    id = db.Column(db.Integer, primary_key=True)
    patient_id = db.Column(db.Integer, db.ForeignKey('patients.id'), nullable=False)
    doctor_id = db.Column(db.Integer, db.ForeignKey('doctors.id'), nullable=False)
    visit_date = db.Column(db.DateTime, default=datetime.utcnow)
    diagnosis = db.Column(db.Text, nullable=False)
    treatment = db.Column(db.Text)
    prescription = db.Column(db.Text)
    notes = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class AdminRequest(db.Model):
    __tablename__ = 'admin_requests'
    id = db.Column(db.Integer, primary_key=True)
    request_type = db.Column(db.String(50), nullable=False)  # booking_change, record_access, etc.
    status = db.Column(db.String(20), default='pending')  # pending, approved, rejected
    patient_id = db.Column(db.Integer, db.ForeignKey('patients.id'))
    details = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    processed_at = db.Column(db.DateTime)
    processed_by = db.Column(db.Integer, db.ForeignKey('doctors.id'))

# Data Analysis Module
class HospitalAnalytics:
    def __init__(self):
        self.data = None
        
    def load_patient_data(self):
        """Load patient data for analysis"""
        patients = Patient.query.all()
        data = []
        for patient in patients:
            data.append({
                'id': patient.id,
                'age': self.calculate_age(patient.date_of_birth),
                'registration_date': patient.created_at,
                'blood_type': patient.blood_type or 'Unknown'
            })
        self.data = pd.DataFrame(data)
        return self.data
    
    def calculate_age(self, dob):
        """Calculate age from date of birth"""
        today = datetime.now().date()
        return today.year - dob.year - ((today.month, today.day) < (dob.month, dob.day))
    
    def generate_age_distribution(self):
        """Generate age distribution chart"""
        if self.data is None:
            self.load_patient_data()
        
        ages = self.data['age'].values
        plt.figure(figsize=(10, 6))
        plt.hist(ages, bins=20, alpha=0.7, color='skyblue', edgecolor='black')
        plt.title('Patient Age Distribution')
        plt.xlabel('Age')
        plt.ylabel('Number of Patients')
        plt.grid(True, alpha=0.3)
        
        # Add statistics
        mean_age = np.mean(ages)
        median_age = np.median(ages)
        plt.axvline(mean_age, color='red', linestyle='--', label=f'Mean: {mean_age:.1f}')
        plt.axvline(median_age, color='green', linestyle='--', label=f'Median: {median_age:.1f}')
        plt.legend()
        
        return self._plot_to_base64()
    
    def generate_appointment_trends(self):
        """Generate appointment trends over time"""
        appointments = Appointment.query.all()
        dates = [apt.appointment_date for apt in appointments]
        
        # Group by month
        date_counts = {}
        for date in dates:
            month_key = date.strftime('%Y-%m')
            date_counts[month_key] = date_counts.get(month_key, 0) + 1
        
        sorted_dates = sorted(date_counts.keys())
        counts = [date_counts[date] for date in sorted_dates]
        
        plt.figure(figsize=(12, 6))
        plt.plot(range(len(sorted_dates)), counts, marker='o', linewidth=2, markersize=8)
        plt.title('Appointment Trends Over Time')
        plt.xlabel('Month')
        plt.ylabel('Number of Appointments')
        plt.xticks(range(len(sorted_dates)), sorted_dates, rotation=45)
        plt.grid(True, alpha=0.3)
        plt.tight_layout()
        
        return self._plot_to_base64()
    
    def generate_blood_type_distribution(self):
        """Generate blood type distribution pie chart"""
        if self.data is None:
            self.load_patient_data()
        
        blood_counts = self.data['blood_type'].value_counts()
        
        plt.figure(figsize=(8, 8))
        colors = ['#FF9999', '#66B2FF', '#99FF99', '#FFCC99', '#FF99CC', '#99CCFF']
        plt.pie(blood_counts.values, labels=blood_counts.index, autopct='%1.1f%%', 
                colors=colors[:len(blood_counts)], startangle=90)
        plt.title('Blood Type Distribution')
        plt.axis('equal')
        
        return self._plot_to_base64()
    
    def _plot_to_base64(self):
        """Convert matplotlib plot to base64 string"""
        img_buffer = io.BytesIO()
        plt.savefig(img_buffer, format='png', dpi=150, bbox_inches='tight')
        img_buffer.seek(0)
        img_base64 = base64.b64encode(img_buffer.getvalue()).decode()
        plt.close()
        return img_base64

# Routes
@app.route('/')
def index():
    """Dashboard home page"""
    total_patients = Patient.query.count()
    total_doctors = Doctor.query.count()
    total_appointments = Appointment.query.count()
    pending_requests = AdminRequest.query.filter_by(status='pending').count()
    
    # Get recent appointments
    recent_appointments = Appointment.query.order_by(Appointment.appointment_date.desc()).limit(5).all()
    
    return render_template('dashboard.html', 
                         total_patients=total_patients,
                         total_doctors=total_doctors,
                         total_appointments=total_appointments,
                         pending_requests=pending_requests,
                         recent_appointments=recent_appointments)

@app.route('/analytics')
def analytics():
    """Analytics dashboard with real-time visualizations"""
    analytics = HospitalAnalytics()
    
    # Generate charts
    age_chart = analytics.generate_age_distribution()
    appointment_chart = analytics.generate_appointment_trends()
    blood_chart = analytics.generate_blood_type_distribution()
    
    # Calculate statistics
    analytics.load_patient_data()
    avg_age = np.mean(analytics.data['age'].values)
    total_patients = len(analytics.data)
    
    return render_template('analytics.html',
                         age_chart=age_chart,
                         appointment_chart=appointment_chart,
                         blood_chart=blood_chart,
                         avg_age=avg_age,
                         total_patients=total_patients)

@app.route('/patients')
def patients():
    """Patients list and management"""
    patients = Patient.query.all()
    return render_template('patients.html', patients=patients)

@app.route('/booking', methods=['GET', 'POST'])
def booking():
    """Appointment booking system"""
    if request.method == 'POST':
        # Process booking form
        patient_id = request.form.get('patient_id')
        doctor_id = request.form.get('doctor_id')
        appointment_date = request.form.get('appointment_date')
        duration = request.form.get('duration', 30)
        notes = request.form.get('notes', '')
        
        # Create new appointment
        new_appointment = Appointment(
            patient_id=patient_id,
            doctor_id=doctor_id,
            appointment_date=datetime.strptime(appointment_date, '%Y-%m-%dT%H:%M'),
            duration=int(duration),
            notes=notes
        )
        
        db.session.add(new_appointment)
        db.session.commit()
        
        flash('Appointment booked successfully!', 'success')
        return redirect(url_for('booking'))
    
    # Get available data for form
    patients = Patient.query.all()
    doctors = Doctor.query.all()
    
    return render_template('booking.html', patients=patients, doctors=doctors)

@app.route('/admin_requests')
def admin_requests():
    """Administrative requests management"""
    requests = AdminRequest.query.order_by(AdminRequest.created_at.desc()).all()
    return render_template('admin_requests.html', requests=requests)

@app.route('/api/process_request/<int:request_id>', methods=['POST'])
def process_request(request_id):
    """Process administrative request"""
    admin_request = AdminRequest.query.get_or_404(request_id)
    action = request.json.get('action')  # 'approve' or 'reject'
    
    if action == 'approve':
        admin_request.status = 'approved'
    elif action == 'reject':
        admin_request.status = 'rejected'
    
    admin_request.processed_at = datetime.utcnow()
    db.session.commit()
    
    return jsonify({'status': 'success', 'new_status': admin_request.status})

# CSV Data Processing
@app.route('/import_patients', methods=['GET', 'POST'])
def import_patients():
    """Import patient data from CSV"""
    if request.method == 'POST':
        file = request.files.get('csv_file')
        if file and file.filename.endswith('.csv'):
            # Process CSV file
            df = pd.read_csv(file)
            
            # Validate and clean data
            processed_data = []
            for index, row in df.iterrows():
                try:
                    # Data validation and cleaning using NumPy
                    if pd.isna(row['first_name']) or pd.isna(row['last_name']):
                        continue
                    
                    # Clean phone number
                    phone = str(row.get('phone', '')).replace('-', '').replace(' ', '')
                    if len(phone) != 10:
                        continue
                    
                    # Validate email
                    email = row.get('email', '')
                    if '@' not in email:
                        continue
                    
                    processed_data.append({
                        'first_name': row['first_name'].strip().title(),
                        'last_name': row['last_name'].strip().title(),
                        'date_of_birth': pd.to_datetime(row['date_of_birth']),
                        'email': email.lower().strip(),
                        'phone': phone,
                        'address': row.get('address', '').strip(),
                        'emergency_contact': row.get('emergency_contact', '').strip(),
                        'blood_type': row.get('blood_type', '').strip().upper()
                    })
                except Exception as e:
                    print(f"Error processing row {index}: {e}")
                    continue
            
            # Insert valid records
            for patient_data in processed_data:
                existing_patient = Patient.query.filter_by(email=patient_data['email']).first()
                if not existing_patient:
                    new_patient = Patient(**patient_data)
                    db.session.add(new_patient)
            
            db.session.commit()
            flash(f'Successfully imported {len(processed_data)} patients!', 'success')
        else:
            flash('Please upload a valid CSV file', 'error')
    
    return render_template('import_patients.html')

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True, host='0.0.0.0', port=5000)
