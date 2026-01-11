from django.db import models
from django.contrib.auth.models import User


class VidNote(models.Model):
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="notes",
        null=True,
        blank=True
    )
    video_url = models.URLField()
    video_title = models.CharField(max_length=200)
    transcript = models.TextField()
    gen_notes = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.video_title} - {self.user.username if self.user else 'No User'}"
