"""
Hospital Management System - Advanced Data Analysis Module
Built with NumPy, Pandas, and Matplotlib for high-performance data processing
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime, timedelta
import io
import base64
from typing import Dict, List, Tuple, Optional
import warnings
warnings.filterwarnings('ignore')

class HospitalDataAnalyzer:
    """
    Advanced data analysis engine for hospital management system
    Features NumPy-optimized processing and Matplotlib visualization
    """
    
    def __init__(self):
        self.patient_data = None
        self.appointment_data = None
        self.medical_data = None
        plt.style.use('seaborn-v0_8')
        sns.set_palette("husl")
    
    def load_data(self, patients_df: pd.DataFrame, appointments_df: pd.DataFrame, medical_df: pd.DataFrame = None):
        """Load and prepare data for analysis"""
        self.patient_data = patients_df.copy()
        self.appointment_data = appointments_df.copy()
        if medical_df is not None:
            self.medical_data = medical_df.copy()
        
        # Data preprocessing with NumPy optimization
        self._preprocess_data()
    
    def _preprocess_data(self):
        """Preprocess data using NumPy for performance"""
        if self.patient_data is not None:
            # Convert dates using NumPy datetime64
            if 'date_of_birth' in self.patient_data.columns:
                self.patient_data['date_of_birth'] = pd.to_datetime(self.patient_data['date_of_birth'])
            
            # Calculate ages using NumPy vectorized operations
            if 'date_of_birth' in self.patient_data.columns:
                today = np.datetime64('today')
                birth_dates = self.patient_data['date_of_birth'].values
                ages = (today - birth_dates).astype('timedelta64[Y]').astype(int)
                self.patient_data['age'] = ages
        
        if self.appointment_data is not None:
            # Convert appointment dates
            if 'appointment_date' in self.appointment_data.columns:
                self.appointment_data['appointment_date'] = pd.to_datetime(self.appointment_data['appointment_date'])
            
            # Extract time components using NumPy
            dates = self.appointment_data['appointment_date'].values
            self.appointment_data['hour'] = pd.Series(dates).dt.hour
            self.appointment_data['day_of_week'] = pd.Series(dates).dt.dayofweek
            self.appointment_data['month'] = pd.Series(dates).dt.month
    
    def generate_comprehensive_report(self) -> Dict:
        """Generate comprehensive analytics report"""
        report = {
            'patient_demographics': self.analyze_patient_demographics(),
            'appointment_patterns': self.analyze_appointment_patterns(),
            'operational_metrics': self.calculate_operational_metrics(),
            'predictions': self.generate_predictions(),
            'recommendations': self.generate_recommendations()
        }
        return report
    
    def analyze_patient_demographics(self) -> Dict:
        """Analyze patient demographics using NumPy"""
        if self.patient_data is None:
            return {}
        
        # Age analysis with NumPy statistics
        ages = self.patient_data['age'].values
        age_stats = {
            'mean_age': float(np.mean(ages)),
            'median_age': float(np.median(ages)),
            'std_age': float(np.std(ages)),
            'min_age': int(np.min(ages)),
            'max_age': int(np.max(ages)),
            'age_percentiles': {
                '25th': float(np.percentile(ages, 25)),
                '75th': float(np.percentile(ages, 75))
            }
        }
        
        # Blood type distribution
        blood_dist = self.patient_data['blood_type'].value_counts().to_dict()
        
        # Gender distribution (if available)
        gender_dist = {}
        if 'gender' in self.patient_data.columns:
            gender_dist = self.patient_data['gender'].value_counts().to_dict()
        
        return {
            'total_patients': len(self.patient_data),
            'age_statistics': age_stats,
            'blood_type_distribution': blood_dist,
            'gender_distribution': gender_dist,
            'registration_trends': self._analyze_registration_trends()
        }
    
    def analyze_appointment_patterns(self) -> Dict:
        """Analyze appointment booking patterns"""
        if self.appointment_data is None:
            return {}
        
        # Time-based analysis
        hourly_dist = self.appointment_data['hour'].value_counts().sort_index().to_dict()
        daily_dist = self.appointment_data['day_of_week'].value_counts().sort_index().to_dict()
        monthly_dist = self.appointment_data['month'].value_counts().sort_index().to_dict()
        
        # Status analysis
        status_dist = self.appointment_data['status'].value_counts().to_dict()
        
        # No-show rate calculation
        total_appointments = len(self.appointment_data)
        no_show_count = status_dist.get('no_show', 0)
        no_show_rate = (no_show_count / total_appointments) * 100 if total_appointments > 0 else 0
        
        # Peak hours identification using NumPy
        peak_hours = self._find_peak_hours()
        
        return {
            'total_appointments': total_appointments,
            'hourly_distribution': hourly_dist,
            'daily_distribution': daily_dist,
            'monthly_distribution': monthly_dist,
            'status_distribution': status_dist,
            'no_show_rate': no_show_rate,
            'peak_hours': peak_hours,
            'booking_trends': self._analyze_booking_trends()
        }
    
    def calculate_operational_metrics(self) -> Dict:
        """Calculate key operational metrics"""
        metrics = {}
        
        if self.appointment_data is not None:
            # Appointment completion rate
            total = len(self.appointment_data)
            completed = len(self.appointment_data[self.appointment_data['status'] == 'completed'])
            completion_rate = (completed / total) * 100 if total > 0 else 0
            
            # Average appointment duration
            avg_duration = self.appointment_data['duration'].mean() if 'duration' in self.appointment_data.columns else 0
            
            metrics['appointment_completion_rate'] = completion_rate
            metrics['average_appointment_duration'] = avg_duration
        
        if self.patient_data is not None:
            # Patient growth rate
            if 'created_at' in self.patient_data.columns:
                self.patient_data['created_at'] = pd.to_datetime(self.patient_data['created_at'])
                monthly_patients = self.patient_data.set_index('created_at').resample('M').size()
                if len(monthly_patients) > 1:
                    growth_rate = ((monthly_patients.iloc[-1] - monthly_patients.iloc[-2]) / 
                                 monthly_patients.iloc[-2]) * 100
                    metrics['patient_growth_rate'] = growth_rate
        
        return metrics
    
    def generate_predictions(self) -> Dict:
        """Generate predictive insights using NumPy"""
        predictions = {}
        
        if self.appointment_data is not None:
            # Predict next month's appointments using trend analysis
            monthly_counts = self.appointment_data.groupby(self.appointment_data['appointment_date'].dt.to_period('M')).size()
            
            if len(monthly_counts) >= 3:
                # Simple linear trend prediction using NumPy
                x = np.arange(len(monthly_counts))
                y = monthly_counts.values
                
                # Calculate trend
                coeffs = np.polyfit(x, y, 1)
                trend = np.poly1d(coeffs)
                
                # Predict next month
                next_month_prediction = max(0, int(trend(len(monthly_counts))))
                predictions['next_month_appointments'] = next_month_prediction
        
        if self.patient_data is not None:
            # Predict patient demographics trends
            age_groups = pd.cut(self.patient_data['age'], bins=[0, 18, 35, 50, 65, 100], 
                              labels=['0-18', '19-35', '36-50', '51-65', '65+'])
            age_distribution = age_groups.value_counts(normalize=True).to_dict()
            predictions['age_distribution_forecast'] = age_distribution
        
        return predictions
    
    def generate_recommendations(self) -> List[str]:
        """Generate data-driven recommendations"""
        recommendations = []
        
        if self.appointment_data is not None:
            # Analyze no-show patterns
            no_show_rate = self.analyze_appointment_patterns().get('no_show_rate', 0)
            if no_show_rate > 15:
                recommendations.append(f"High no-show rate ({no_show_rate:.1f}%). Consider implementing reminder system.")
            
            # Peak hour analysis
            peak_hours = self._find_peak_hours()
            if peak_hours:
                recommendations.append(f"Peak booking hours: {', '.join(map(str, peak_hours))}. Consider staff scheduling adjustments.")
        
        if self.patient_data is not None:
            # Age-based recommendations
            avg_age = np.mean(self.patient_data['age'].values)
            if avg_age > 50:
                recommendations.append("Aging patient population. Consider expanding geriatric services.")
            elif avg_age < 30:
                recommendations.append("Young patient population. Focus on pediatric and family medicine services.")
        
        return recommendations
    
    def _analyze_registration_trends(self) -> Dict:
        """Analyze patient registration trends over time"""
        if 'created_at' not in self.patient_data.columns:
            return {}
        
        self.patient_data['created_at'] = pd.to_datetime(self.patient_data['created_at'])
        monthly_registrations = self.patient_data.set_index('created_at').resample('M').size()
        
        return {
            'monthly_registrations': monthly_registrations.to_dict(),
            'trend_direction': 'increasing' if monthly_registrations.is_monotonic_increasing else 'stable'
        }
    
    def _analyze_booking_trends(self) -> Dict:
        """Analyze appointment booking trends"""
        if 'appointment_date' not in self.appointment_data.columns:
            return {}
        
        # Weekly patterns
        weekly_bookings = self.appointment_data.groupby(self.appointment_data['appointment_date'].dt.dayofweek).size()
        
        return {
            'weekly_patterns': weekly_bookings.to_dict(),
            'busiest_day': weekly_bookings.idxmax() if not weekly_bookings.empty else None
        }
    
    def _find_peak_hours(self) -> List[int]:
        """Find peak booking hours using NumPy"""
        if 'hour' not in self.appointment_data.columns:
            return []
        
        hourly_counts = self.appointment_data['hour'].value_counts()
        
        # Find hours above 75th percentile
        threshold = np.percentile(hourly_counts.values, 75)
        peak_hours = hourly_counts[hourly_counts >= threshold].index.tolist()
        
        return sorted(peak_hours)
    
    def create_visualization_dashboard(self) -> Dict[str, str]:
        """Create comprehensive visualization dashboard"""
        visualizations = {}
        
        # Patient Age Distribution
        visualizations['age_distribution'] = self._create_age_distribution_chart()
        
        # Appointment Trends
        visualizations['appointment_trends'] = self._create_appointment_trends_chart()
        
        # Blood Type Distribution
        visualizations['blood_type_distribution'] = self._create_blood_type_chart()
        
        # Weekly Patterns
        visualizations['weekly_patterns'] = self._create_weekly_patterns_chart()
        
        # Status Distribution
        visualizations['status_distribution'] = self._create_status_distribution_chart()
        
        return visualizations
    
    def _create_age_distribution_chart(self) -> str:
        """Create age distribution histogram"""
        if self.patient_data is None or 'age' not in self.patient_data.columns:
            return ""
        
        plt.figure(figsize=(10, 6))
        ages = self.patient_data['age'].values
        
        # Create histogram with NumPy-optimized bins
        counts, bins, patches = plt.hist(ages, bins=20, alpha=0.7, color='skyblue', edgecolor='black')
        
        # Add statistical annotations
        mean_age = np.mean(ages)
        median_age = np.median(ages)
        plt.axvline(mean_age, color='red', linestyle='--', label=f'Mean: {mean_age:.1f}')
        plt.axvline(median_age, color='green', linestyle='--', label=f'Median: {median_age:.1f}')
        
        plt.title('Patient Age Distribution', fontsize=14, fontweight='bold')
        plt.xlabel('Age', fontsize=12)
        plt.ylabel('Number of Patients', fontsize=12)
        plt.legend()
        plt.grid(True, alpha=0.3)
        
        return self._save_chart_as_base64()
    
    def _create_appointment_trends_chart(self) -> str:
        """Create appointment trends over time"""
        if self.appointment_data is None:
            return ""
        
        plt.figure(figsize=(12, 6))
        
        # Group by month
        monthly_appointments = self.appointment_data.groupby(
            self.appointment_data['appointment_date'].dt.to_period('M')
        ).size()
        
        plt.plot(range(len(monthly_appointments)), monthly_appointments.values, 
                marker='o', linewidth=2, markersize=8, color='purple')
        
        # Add trend line
        x = np.arange(len(monthly_appointments))
        z = np.polyfit(x, monthly_appointments.values, 1)
        p = np.poly1d(z)
        plt.plot(x, p(x), "r--", alpha=0.8, label='Trend')
        
        plt.title('Appointment Trends Over Time', fontsize=14, fontweight='bold')
        plt.xlabel('Month', fontsize=12)
        plt.ylabel('Number of Appointments', fontsize=12)
        plt.xticks(range(len(monthly_appointments)), 
                  [str(period) for period in monthly_appointments.index], rotation=45)
        plt.legend()
        plt.grid(True, alpha=0.3)
        plt.tight_layout()
        
        return self._save_chart_as_base64()
    
    def _create_blood_type_chart(self) -> str:
        """Create blood type distribution pie chart"""
        if self.patient_data is None or 'blood_type' not in self.patient_data.columns:
            return ""
        
        plt.figure(figsize=(8, 8))
        blood_counts = self.patient_data['blood_type'].value_counts()
        
        colors = ['#FF9999', '#66B2FF', '#99FF99', '#FFCC99', '#FF99CC', '#99CCFF']
        plt.pie(blood_counts.values, labels=blood_counts.index, autopct='%1.1f%%',
                colors=colors[:len(blood_counts)], startangle=90)
        
        plt.title('Blood Type Distribution', fontsize=14, fontweight='bold')
        plt.axis('equal')
        
        return self._save_chart_as_base64()
    
    def _create_weekly_patterns_chart(self) -> str:
        """Create weekly appointment patterns"""
        if self.appointment_data is None:
            return ""
        
        plt.figure(figsize=(10, 6))
        
        # Day names
        day_names = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']
        weekly_counts = self.appointment_data['day_of_week'].value_counts().sort_index()
        
        bars = plt.bar(range(len(weekly_counts)), weekly_counts.values, 
                      color='lightcoral', alpha=0.8)
        
        # Add value labels on bars
        for bar in bars:
            height = bar.get_height()
            plt.text(bar.get_x() + bar.get_width()/2., height,
                    f'{int(height)}', ha='center', va='bottom')
        
        plt.title('Weekly Appointment Patterns', fontsize=14, fontweight='bold')
        plt.xlabel('Day of Week', fontsize=12)
        plt.ylabel('Number of Appointments', fontsize=12)
        plt.xticks(range(len(weekly_counts)), [day_names[i] for i in weekly_counts.index])
        plt.grid(True, alpha=0.3, axis='y')
        
        return self._save_chart_as_base64()
    
    def _create_status_distribution_chart(self) -> str:
        """Create appointment status distribution"""
        if self.appointment_data is None:
            return ""
        
        plt.figure(figsize=(8, 6))
        
        status_counts = self.appointment_data['status'].value_counts()
        colors = {'completed': 'green', 'scheduled': 'blue', 'cancelled': 'red', 'no_show': 'orange'}
        
        bars = plt.bar(status_counts.index, status_counts.values,
                      color=[colors.get(status, 'gray') for status in status_counts.index])
        
        # Add percentage labels
        total = sum(status_counts.values)
        for bar in bars:
            height = bar.get_height()
            percentage = (height / total) * 100
            plt.text(bar.get_x() + bar.get_width()/2., height,
                    f'{percentage:.1f}%', ha='center', va='bottom')
        
        plt.title('Appointment Status Distribution', fontsize=14, fontweight='bold')
        plt.xlabel('Status', fontsize=12)
        plt.ylabel('Number of Appointments', fontsize=12)
        plt.grid(True, alpha=0.3, axis='y')
        
        return self._save_chart_as_base64()
    
    def _save_chart_as_base64(self) -> str:
        """Save matplotlib chart as base64 string"""
        img_buffer = io.BytesIO()
        plt.savefig(img_buffer, format='png', dpi=150, bbox_inches='tight')
        img_buffer.seek(0)
        img_base64 = base64.b64encode(img_buffer.getvalue()).decode()
        plt.close()
        return img_base64
    
    def export_analysis_report(self, filename: str = 'hospital_analysis_report.csv') -> str:
        """Export comprehensive analysis report to CSV"""
        report_data = []
        
        # Patient demographics
        demographics = self.analyze_patient_demographics()
        if demographics:
            report_data.append(['Metric', 'Value'])
            report_data.append(['Total Patients', demographics.get('total_patients', 0)])
            report_data.append(['Mean Age', f"{demographics.get('age_statistics', {}).get('mean_age', 0):.1f}"])
            report_data.append(['Median Age', f"{demographics.get('age_statistics', {}).get('median_age', 0):.1f}"])
        
        # Appointment patterns
        patterns = self.analyze_appointment_patterns()
        if patterns:
            report_data.append(['Total Appointments', patterns.get('total_appointments', 0)])
            report_data.append(['No-show Rate', f"{patterns.get('no_show_rate', 0):.1f}%"])
            report_data.append(['Completion Rate', f"{self.calculate_operational_metrics().get('appointment_completion_rate', 0):.1f}%"])
        
        # Export to CSV
        df = pd.DataFrame(report_data)
        df.to_csv(filename, index=False, header=False)
        
        return filename

# Example usage and testing
if __name__ == "__main__":
    # Create sample data for testing
    np.random.seed(42)
    
    # Sample patient data
    patients_data = {
        'id': range(1, 101),
        'first_name': [f'Patient_{i}' for i in range(1, 101)],
        'last_name': [f'Last_{i}' for i in range(1, 101)],
        'date_of_birth': pd.date_range('1950-01-01', '2005-12-31', periods=100),
        'email': [f'patient_{i}@email.com' for i in range(1, 101)],
        'phone': [f'555{i:06d}' for i in range(1000000, 1000100)],
        'blood_type': np.random.choice(['A+', 'A-', 'B+', 'B-', 'AB+', 'AB-', 'O+', 'O-'], 100),
        'created_at': pd.date_range('2020-01-01', '2023-12-31', periods=100)
    }
    
    # Sample appointment data
    appointments_data = {
        'id': range(1, 501),
        'patient_id': np.random.randint(1, 101, 500),
        'doctor_id': np.random.randint(1, 11, 500),
        'appointment_date': pd.date_range('2023-01-01', '2023-12-31', periods=500),
        'duration': np.random.choice([15, 30, 45, 60], 500),
        'status': np.random.choice(['scheduled', 'completed', 'cancelled', 'no_show'], 500, p=[0.3, 0.5, 0.15, 0.05])
    }
    
    patients_df = pd.DataFrame(patients_data)
    appointments_df = pd.DataFrame(appointments_data)
    
    # Initialize analyzer
    analyzer = HospitalDataAnalyzer()
    analyzer.load_data(patients_df, appointments_df)
    
    # Generate comprehensive report
    report = analyzer.generate_comprehensive_report()
    
    # Create visualizations
    visualizations = analyzer.create_visualization_dashboard()
    
    # Export report
    analyzer.export_analysis_report()
    
    print("Hospital Data Analysis Complete!")
    print(f"Generated {len(visualizations)} visualizations")
    print(f"Report exported to hospital_analysis_report.csv")
