# detector/models.py
from django.db import models
from django.contrib.auth.models import User
class ModelVersion(models.Model):
    version_number = models.CharField(max_length=20, unique=True)
    description = models.TextField(blank=True)
    model_path = models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return self.version_number
class Category(models.Model):
    name = models.CharField(max_length=50, unique=True)
    def __str__(self):
        return self.name
class Prediction(models.Model):
    RESULT_CHOICES = [('Fake', 'Fake'), ('Real', 'Real')]
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    input_text = models.TextField()
    result = models.CharField(max_length=4, choices=RESULT_CHOICES)
    confidence_score = models.FloatField()
    model_version = models.ForeignKey(ModelVersion, on_delete=models.PROTECT)
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, blank=True)
    timestamp = models.DateTimeField(auto_now_add=True)
    is_bookmarked = models.BooleanField(default=False)
    is_flagged = models.BooleanField(default=False)
    flagged_reason = models.TextField(blank=True)
    def __str__(self):
        return f"{self.user.username} - {self.result} ({self.confidence_score:.2f})"
class Comment(models.Model):
    prediction = models.ForeignKey(Prediction, related_name='comments', on_delete=models.CASCADE)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return f"Comment by {self.user.username} on {self.prediction.id}"