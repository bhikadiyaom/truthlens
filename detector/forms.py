# # detector/forms.py

# from django import forms
# from django.contrib.auth.forms import UserCreationForm
# from django.contrib.auth.models import User

# # This is the form for creating a new user account.
# # Your views.py file needs this for the registration page.
# class CustomUserCreationForm(UserCreationForm):
#     email = forms.EmailField(required=True)
    
#     class Meta(UserCreationForm.Meta):
#         model = User
#         fields = UserCreationForm.Meta.fields + ('email',)

# # This is the form for the main text input on the 'Detect' page.
# class NewsTextForm(forms.Form):
#     news_text = forms.CharField(
#         widget=forms.Textarea(
#             attrs={
#                 'class': 'form-control',
#                 'rows': 10,
#                 'placeholder': 'Paste a news article or text here to analyze its authenticity...'
#             }
#         ),
#         label=""
#     )

# # This form is for the "Was this prediction wrong?" button.
# class FlagPredictionForm(forms.Form):
#     reason = forms.CharField(
#         widget=forms.Textarea(
#             attrs={
#                 'class': 'form-control',
#                 'rows': 3,
#                 'placeholder': 'Optional: Why do you think this prediction was wrong?'
#             }
#         ),
#         required=False
#     )
















# detector/forms.py
from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
class CustomUserCreationForm(UserCreationForm):
    email = forms.EmailField(required=True)
    class Meta(UserCreationForm.Meta):
        model = User
        fields = UserCreationForm.Meta.fields + ('email',)
class NewsTextForm(forms.Form):
    news_text = forms.CharField(widget=forms.Textarea(attrs={'class': 'form-control','rows': 10,'placeholder': 'Paste a news article or text here...'}),label="")
class FlagPredictionForm(forms.Form):
    reason = forms.CharField(widget=forms.Textarea(attrs={'class': 'form-control','rows': 3,'placeholder': 'Optional: Why do you think this was wrong?'}),required=False)