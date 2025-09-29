from django.db import models
from django.contrib.auth import get_user_model


class UserActivity(models.Model):
    ACTION_TYPES = [
        ('login', 'Login'),
        ('report_submission', 'Report Submission'),
        ('evidence_upload', 'Evidence Upload'),
        ('evidence_deletion', 'Evidence Deletion'),
        ('case_resolution', 'Case Resolution'),
    ]

    user = models.ForeignKey(
        get_user_model(),
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name="activities"
    )
    action_type = models.CharField(max_length=50, choices=ACTION_TYPES)
    description = models.TextField(blank=True)
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        user = self.user.username if self.user else "Anonymous"
        return f"{user} - {self.action_type} at {self.timestamp:%Y-%m-%d %H:%M}"
