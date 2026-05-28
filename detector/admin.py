# detector/admin.py

from django.contrib import admin
from .models import ModelVersion, Category, Prediction, Comment

# This tells Django to show these models in the admin interface.
# This allows you to view, add, edit, and delete records from the database
# through a user-friendly web page.

admin.site.register(ModelVersion)
admin.site.register(Category)
admin.site.register(Prediction)
admin.site.register(Comment)