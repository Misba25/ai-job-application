from django.test import TestCase

# Create your tests here.
from django.db import models
from django.utils import timezone
from .utils import encrypt_data, decrypt_data


# 🔐 Users — Encrypted login credentials for each portal
class Users(models.Model):
    user_id = models.AutoField(primary_key=True)
    portal = models.CharField(max_length=50)
    AES_creds = models.TextField()  # Encrypted credentials (JSON or string)
    created_at = models.DateTimeField(default=timezone.now)

    def save(self, *args, **kwargs):
        # Ensure encryption before saving
        if not self.AES_creds.startswith("enc:"):
            self.AES_creds = "enc:" + encrypt_data(self.AES_creds)
        super().save(*args, **kwargs)

    def get_credentials(self):
        return decrypt_data(self.AES_creds.replace("enc:", ""))

    def __str__(self):
        return f"{self.portal} User"


# 📄 Resumes — Uploaded resume files
class Resumes(models.Model):
    resume_id = models.AutoField(primary_key=True)
    filename = models.CharField(max_length=200)
    upload_date = models.DateTimeField(default=timezone.now)
    file = models.FileField(upload_to="resumes/")

    def __str__(self):
        return self.filename


# 🧠 Resume_Data — Parsed information (skills, experience, education)
class ResumeData(models.Model):
    resume = models.ForeignKey(Resumes, on_delete=models.CASCADE)
    skills = models.TextField(blank=True)
    exp = models.TextField(blank=True)
    education = models.TextField(blank=True)

    def __str__(self):
        return f"Parsed Data for {self.resume.filename}"


# 💼 Job_Posts — Filtered jobs (≤ 1 day old)
class JobPosts(models.Model):
    job_id = models.AutoField(primary_key=True)
    portal = models.CharField(max_length=100)
    title = models.CharField(max_length=255, blank=True)
    company = models.CharField(max_length=255, blank=True)
    location = models.CharField(max_length=255, blank=True)
    post_date = models.DateField()
    url = models.URLField(blank=True)

    def __str__(self):
        return f"{self.portal} - {self.title}"


# ❓ Questions — Screening questions extracted from job listings
class Questions(models.Model):
    question_id = models.AutoField(primary_key=True)
    job = models.ForeignKey(JobPosts, on_delete=models.CASCADE)
    question = models.TextField()

    def __str__(self):
        return f"Q for {self.job.title}"


# 💬 Answers — AI-generated responses
class Answers(models.Model):
    answer_id = models.AutoField(primary_key=True)
    question = models.ForeignKey(Questions, on_delete=models.CASCADE)
    answer = models.TextField()

    def __str__(self):
        return f"A: {self.answer[:50]}..."


# 📝 Applications — Log of job submissions
class Applications(models.Model):
    app_id = models.AutoField(primary_key=True)
    job = models.ForeignKey(JobPosts, on_delete=models.CASCADE)
    portal = models.CharField(max_length=100)
    status = models.CharField(max_length=100, default="pending")
    applied_at = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f"{self.portal} → {self.status}"


# ⏱️ Runtime_Log — Session data (start/stop)
class RuntimeLog(models.Model):
    session_id = models.CharField(max_length=255, primary_key=True)
    start_time = models.DateTimeField(default=timezone.now)
    end_time = models.DateTimeField(null=True, blank=True)
    duration = models.IntegerField(null=True, blank=True)  # in seconds

    def __str__(self):
        return f"Session {self.session_id}"
