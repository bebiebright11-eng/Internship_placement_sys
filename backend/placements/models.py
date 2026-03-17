from django.db import models
from django.contrib.auth.models import AbstractUser

# 1. USER MODEL
# Satisfies: "Create account", "Log in", and "Identify roles"
class User(AbstractUser):
    ROLE_CHOICES = (
        ('student', 'Student'),
        ('admin', 'Internship Administrator'),
        ('workplace_sup', 'Workplace Supervisor'),
        ('academic_sup', 'Academic Supervisor'),
    )
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='student')

    def __str__(self):
        return f"{self.username} ({self.get_role_display()})"


# 2. ORGANIZATION MODEL
# Satisfies: "Register organizations" and "View registered organizations"
class Organization(models.Model):
    name = models.CharField(max_length=255)
    location = models.CharField(max_length=255)
    industry = models.CharField(max_length=100, blank=True)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name


# 3. INTERNSHIP PLACEMENT MODEL
# Satisfies: "Submit application", "Track status", "Assign supervisors", and "Final evaluation"
class InternshipPlacement(models.Model):
    STATUS_CHOICES = (
        ('pending', 'Pending'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
    )

    student = models.OneToOneField(User, on_delete=models.CASCADE, related_name='placement')
    organization = models.ForeignKey(Organization, on_delete=models.CASCADE, related_name='placements')
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='pending')
    
    # Assignments (User Stories 3.2, 3.3, 3.4)
    workplace_supervisor = models.CharField(max_length=255, blank=True, help_text="Assigned by Organization")
    academic_supervisor = models.ForeignKey(
        User, 
        on_delete=models.SET_NULL, 
        null=True, 
        blank=True, 
        related_name='academic_students',
        limit_choices_to={'role': 'academic_sup'}
    )

    # Evaluation (User Stories 3.1 & 3.3)
    final_score = models.IntegerField(null=True, blank=True)
    final_evaluation_comments = models.TextField(blank=True)

    def __str__(self):
        return f"{self.student.username} at {self.organization.name}"


# 4. WEEKLY LOG MODEL
# Satisfies: "Upload weekly logs", "Record attendance", and "Receive feedback"
class WeeklyLog(models.Model):
    placement = models.ForeignKey(InternshipPlacement, on_delete=models.CASCADE, related_name='logs')
    week_number = models.PositiveIntegerField()
    tasks_performed = models.TextField()
    challenges = models.TextField(blank=True)
    attendance_days = models.PositiveIntegerField(default=5)
    
    # Feedback (User Story 3.4)
    supervisor_feedback = models.TextField(blank=True)
    submitted_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Week {self.week_number} - {self.placement.student.username}"
