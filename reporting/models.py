from django.db import models
from django.conf import settings


class CaseReport(models.Model):
    VIOLENCE_TYPES = [
        ('sexual', 'Sexual Violence'),
        ('physical', 'Physical Violence'),
        ('emotional', 'Emotional Violence'),
        ('economic', 'Economic Violence'),
        ('other', 'Other'),
    ]

    reporter = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="reports"
    )
    anonymous = models.BooleanField(default=True)
    incident_description = models.TextField()
    violence_type = models.CharField(max_length=20, choices=VIOLENCE_TYPES)
    location = models.CharField(max_length=255)
    date_of_incident = models.DateField()
    date_reported = models.DateTimeField(auto_now_add=True)
    is_resolved = models.BooleanField(default=False)

    def __str__(self):
        return f"Case {self.id} - {self.violence_type}"


def evidence_upload_path(instance, filename):
    return f"evidence/case_{instance.case_report.id}/{filename}"


class Evidence(models.Model):
    case_report = models.ForeignKey(
        CaseReport,
        on_delete=models.CASCADE,
        related_name="evidences"
    )
    file = models.FileField(upload_to=evidence_upload_path)
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Evidence for Case {self.case_report.id}"
