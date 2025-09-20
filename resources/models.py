from django.db import models

class Resource(models.Model):
    RESOURCE_TYPES = [
        ('legal', 'Legal'),
        ('medical', 'Medical'),
        ('counseling', 'Counseling'),
        ('education', 'Education'),
        ('other', 'Other'),
    ]

    title = models.CharField(max_length=255)
    resource_type = models.CharField(max_length=20, choices=RESOURCE_TYPES)
    description = models.TextField()
    url = models.URLField(blank=True, null=True)
    contact_info = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
