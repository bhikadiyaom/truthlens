# # detector/views.py

# import pickle
# from django.shortcuts import render, redirect, get_object_or_404
# from django.contrib.auth import login
# from django.contrib.auth.decorators import login_required
# from django.db.models import Count, Avg

# # Import your forms and models
# from .forms import CustomUserCreationForm, NewsTextForm, FlagPredictionForm
# from .models import Prediction, ModelVersion, Category

# # --- Load the AI Model and Vectorizer ---
# model_path = 'detector/ml_model/fake_news_model.pkl'
# vectorizer_path = 'detector/ml_model/vectorizer.pkl'

# with open(model_path, 'rb') as model_file:
#     model = pickle.load(model_file)
# with open(vectorizer_path, 'rb') as vectorizer_file:
#     vectorizer = pickle.load(vectorizer_file)

# # --- Page Views ---

# def home_page(request):
#     return render(request, 'home.html')

# def about_page(request):
#     return render(request, 'about.html')

# @login_required
# def detect_page(request):
#     form = NewsTextForm()
#     prediction_result = None

#     if request.method == 'POST':
#         form = NewsTextForm(request.POST)
#         if form.is_valid():
#             news_text = form.cleaned_data['news_text']

#             vectorized_text = vectorizer.transform([news_text])
#             prediction = model.predict(vectorized_text)[0]
#             confidence_scores = model.decision_function(vectorized_text)[0]
#             confidence = abs(confidence_scores)

#             model_version = ModelVersion.objects.get(version_number='1.0')

#             saved_prediction = Prediction.objects.create(
#                 user=request.user,
#                 input_text=news_text,
#                 result=prediction,
#                 confidence_score=confidence,
#                 model_version=model_version
#             )
#             prediction_result = saved_prediction

#     context = {
#         'form': form,
#         'prediction': prediction_result
#     }
#     return render(request, 'detect.html', context)

# @login_required
# def history_page(request):
#     predictions = Prediction.objects.filter(user=request.user).order_by('-timestamp')
#     context = {'predictions': predictions}
#     return render(request, 'history.html', context)

# @login_required
# def dashboard_page(request):
#     user_predictions = Prediction.objects.filter(user=request.user)
    
#     total_predictions = user_predictions.count()
#     fake_count = user_predictions.filter(result='FAKE').count()
#     real_count = user_predictions.filter(result='REAL').count()
#     avg_confidence = user_predictions.aggregate(avg_score=Avg('confidence_score'))['avg_score']

#     context = {
#         'total_predictions': total_predictions,
#         'fake_count': fake_count,
#         'real_count': real_count,
#         'avg_confidence': avg_confidence or 0,
#     }
#     return render(request, 'dashboard.html', context)

# def register_page(request):
#     if request.method == 'POST':
#         form = CustomUserCreationForm(request.POST)
#         if form.is_valid():
#             user = form.save()
#             login(request, user)
#             return redirect('detect')
#     else:
#         form = CustomUserCreationForm()
#     return render(request, 'registration/register.html', {'form': form})

# @login_required
# def flag_prediction(request, prediction_id):
#     prediction = get_object_or_404(Prediction, id=prediction_id, user=request.user)
#     if request.method == 'POST':
#         prediction.is_flagged = True
#         prediction.save()
#     return redirect('history')






















# detector/views.py
import pickle
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.db.models import Count, Avg
from .forms import CustomUserCreationForm, NewsTextForm, FlagPredictionForm
from .models import Prediction, ModelVersion, Category
model_path = 'detector/ml_model/fake_news_model.pkl'
vectorizer_path = 'detector/ml_model/vectorizer.pkl'
with open(model_path, 'rb') as model_file:
    model = pickle.load(model_file)
with open(vectorizer_path, 'rb') as vectorizer_file:
    vectorizer = pickle.load(vectorizer_file)
def home_page(request):
    return render(request, 'home.html')
def about_page(request):
    return render(request, 'about.html')
@login_required
def detect_page(request):
    form = NewsTextForm()
    prediction_result = None
    if request.method == 'POST':
        form = NewsTextForm(request.POST)
        if form.is_valid():
            news_text = form.cleaned_data['news_text']
            vectorized_text = vectorizer.transform([news_text])
            prediction = model.predict(vectorized_text)[0]
            confidence_scores = model.decision_function(vectorized_text)[0]
            confidence = abs(confidence_scores)
            model_version = ModelVersion.objects.get(version_number='1.0')
            saved_prediction = Prediction.objects.create(user=request.user,input_text=news_text,result=prediction,confidence_score=confidence,model_version=model_version)
            prediction_result = saved_prediction
    context = {'form': form,'prediction': prediction_result}
    return render(request, 'detect.html', context)
@login_required
def history_page(request):
    predictions = Prediction.objects.filter(user=request.user).order_by('-timestamp')
    context = {'predictions': predictions}
    return render(request, 'history.html', context)
@login_required
def dashboard_page(request):
    user_predictions = Prediction.objects.filter(user=request.user)
    total_predictions = user_predictions.count()
    fake_count = user_predictions.filter(result='FAKE').count()
    real_count = user_predictions.filter(result='REAL').count()
    avg_confidence = user_predictions.aggregate(avg_score=Avg('confidence_score'))['avg_score']
    context = {'total_predictions': total_predictions,'fake_count': fake_count,'real_count': real_count,'avg_confidence': avg_confidence or 0,}
    return render(request, 'dashboard.html', context)
def register_page(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('detect')
    else:
        form = CustomUserCreationForm()
    return render(request, 'registration/register.html', {'form': form})
@login_required
def flag_prediction(request, prediction_id):
    prediction = get_object_or_404(Prediction, id=prediction_id, user=request.user)
    if request.method == 'POST':
        prediction.is_flagged = True
        prediction.save()
    return redirect('history')