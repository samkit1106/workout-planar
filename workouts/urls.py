from django.urls import path
from . import views

urlpatterns = [
    path('', views.landing_page, name='landing'),
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('onboarding/profile/', views.onboarding_profile, name='onboarding_profile'),
    path('onboarding/preferences/', views.onboarding_preferences, name='onboarding_preferences'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('plan/<int:plan_id>/', views.plan_detail, name='plan_detail'),
    path('workout/<int:workout_id>/', views.daily_workout_detail, name='daily_workout'),
    path('workout/<int:workout_id>/log/', views.log_workout, name='log_workout'),
    path('progress/', views.progress_view, name='progress'),
    path('history/', views.session_history, name='session_history'),
    path('plan/<int:plan_id>/week/<int:week_number>/review/', views.weekly_review, name='weekly_review'),
    path('exercises/', views.exercise_library, name='exercise_library'),
    path('progress-photos/', views.progress_photos, name='progress_photos'),
    path('progress-photos/delete/<int:photo_id>/', views.delete_progress_photo, name='delete_progress_photo'),
    path('form-checker/', views.form_checker, name='form_checker'),
    path('diet-plan/', views.diet_plan, name='diet_plan'),
    path('diet-plan/generator/', views.diet_generator, name='diet_generator'),
]
