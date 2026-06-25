import json
import datetime
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm
from django.contrib import messages
from django.db.models import Avg, Count, Q
from django.utils import timezone

from .models import (
    UserProfile, WorkoutPreferences, WorkoutPlan, WeeklySchedule,
    DailyWorkout, Exercise, WorkoutSession, ActualExerciseEntry,
    SessionScore, WeeklyPerformanceReport, Improvement, ProgressPhoto
)
from .forms import (
    UserRegistrationForm, UserProfileForm, WorkoutPreferencesForm,
    WorkoutLogForm
)
from .scoring import calculate_session_score, generate_weekly_report

# ─── Workout Templates by Goal ──────────────────────────────────────────────

EXERCISE_TEMPLATES = {
    'muscle_gain': {
        'push': [
            {'name': 'Bench Press', 'type': 'strength', 'sets': 4, 'reps': 8, 'weight': 60.0, 'rest_seconds': 90, 'equipment': ['barbell'], 'target_muscle_groups': ['chest', 'triceps', 'shoulders']},
            {'name': 'Overhead Press', 'type': 'strength', 'sets': 3, 'reps': 10, 'weight': 40.0, 'rest_seconds': 90, 'equipment': ['barbell'], 'target_muscle_groups': ['shoulders', 'triceps']},
            {'name': 'Incline Dumbbell Press', 'type': 'strength', 'sets': 3, 'reps': 10, 'weight': 22.0, 'rest_seconds': 60, 'equipment': ['dumbbell'], 'target_muscle_groups': ['chest', 'shoulders']},
            {'name': 'Tricep Dips', 'type': 'strength', 'sets': 3, 'reps': 12, 'weight': None, 'rest_seconds': 60, 'equipment': [], 'target_muscle_groups': ['triceps']},
            {'name': 'Lateral Raises', 'type': 'strength', 'sets': 3, 'reps': 15, 'weight': 10.0, 'rest_seconds': 45, 'equipment': ['dumbbell'], 'target_muscle_groups': ['shoulders']},
        ],
        'pull': [
            {'name': 'Deadlift', 'type': 'strength', 'sets': 4, 'reps': 5, 'weight': 80.0, 'rest_seconds': 120, 'equipment': ['barbell'], 'target_muscle_groups': ['back', 'hamstrings', 'glutes']},
            {'name': 'Barbell Rows', 'type': 'strength', 'sets': 4, 'reps': 8, 'weight': 50.0, 'rest_seconds': 90, 'equipment': ['barbell'], 'target_muscle_groups': ['back', 'biceps']},
            {'name': 'Pull-ups', 'type': 'strength', 'sets': 3, 'reps': 8, 'weight': None, 'rest_seconds': 90, 'equipment': ['pull_up_bar'], 'target_muscle_groups': ['back', 'biceps']},
            {'name': 'Dumbbell Curls', 'type': 'strength', 'sets': 3, 'reps': 12, 'weight': 14.0, 'rest_seconds': 60, 'equipment': ['dumbbell'], 'target_muscle_groups': ['biceps']},
            {'name': 'Face Pulls', 'type': 'strength', 'sets': 3, 'reps': 15, 'weight': 20.0, 'rest_seconds': 45, 'equipment': ['cable_machine'], 'target_muscle_groups': ['rear delts', 'back']},
        ],
        'legs': [
            {'name': 'Squat', 'type': 'strength', 'sets': 4, 'reps': 8, 'weight': 70.0, 'rest_seconds': 120, 'equipment': ['barbell'], 'target_muscle_groups': ['quads', 'glutes', 'hamstrings']},
            {'name': 'Romanian Deadlift', 'type': 'strength', 'sets': 3, 'reps': 10, 'weight': 60.0, 'rest_seconds': 90, 'equipment': ['barbell'], 'target_muscle_groups': ['hamstrings', 'glutes']},
            {'name': 'Leg Press', 'type': 'strength', 'sets': 3, 'reps': 12, 'weight': 100.0, 'rest_seconds': 90, 'equipment': [], 'target_muscle_groups': ['quads', 'glutes']},
            {'name': 'Walking Lunges', 'type': 'strength', 'sets': 3, 'reps': 12, 'weight': 16.0, 'rest_seconds': 60, 'equipment': ['dumbbell'], 'target_muscle_groups': ['quads', 'glutes']},
            {'name': 'Calf Raises', 'type': 'strength', 'sets': 4, 'reps': 20, 'weight': None, 'rest_seconds': 45, 'equipment': [], 'target_muscle_groups': ['calves']},
        ],
    },
    'fat_loss': {
        'hiit': [
            {'name': 'Jump Rope', 'type': 'cardio', 'sets': None, 'reps': None, 'weight': None, 'duration_minutes': 5.0, 'intensity': 8, 'rest_seconds': 60, 'equipment': [], 'target_muscle_groups': ['full body']},
            {'name': 'Burpees', 'type': 'strength', 'sets': 4, 'reps': 15, 'weight': None, 'rest_seconds': 45, 'equipment': [], 'target_muscle_groups': ['full body']},
            {'name': 'Mountain Climbers', 'type': 'core', 'sets': 4, 'reps': 20, 'weight': None, 'rest_seconds': 30, 'equipment': [], 'target_muscle_groups': ['core', 'shoulders']},
            {'name': 'High Knees', 'type': 'cardio', 'sets': 4, 'reps': None, 'duration_minutes': 1.0, 'intensity': 9, 'rest_seconds': 30, 'equipment': [], 'target_muscle_groups': ['legs', 'core']},
            {'name': 'Box Jumps', 'type': 'cardio', 'sets': 3, 'reps': 10, 'weight': None, 'rest_seconds': 60, 'equipment': [], 'target_muscle_groups': ['legs', 'glutes']},
        ],
        'circuit': [
            {'name': 'Push-ups', 'type': 'strength', 'sets': 3, 'reps': 15, 'weight': None, 'rest_seconds': 30, 'equipment': [], 'target_muscle_groups': ['chest', 'triceps']},
            {'name': 'Bodyweight Squats', 'type': 'strength', 'sets': 3, 'reps': 20, 'weight': None, 'rest_seconds': 30, 'equipment': [], 'target_muscle_groups': ['quads', 'glutes']},
            {'name': 'Plank', 'type': 'core', 'sets': 3, 'reps': None, 'duration_minutes': 1.0, 'intensity': 7, 'rest_seconds': 30, 'equipment': [], 'target_muscle_groups': ['core']},
            {'name': 'Jump Squats', 'type': 'cardio', 'sets': 3, 'reps': 15, 'weight': None, 'rest_seconds': 45, 'equipment': [], 'target_muscle_groups': ['legs']},
            {'name': 'Bicycle Crunches', 'type': 'core', 'sets': 3, 'reps': 20, 'weight': None, 'rest_seconds': 30, 'equipment': [], 'target_muscle_groups': ['core']},
        ],
    },
    'strength': {
        'push': [
            {'name': 'Bench Press', 'type': 'strength', 'sets': 5, 'reps': 5, 'weight': 80.0, 'rest_seconds': 180, 'equipment': ['barbell'], 'target_muscle_groups': ['chest', 'triceps']},
            {'name': 'Overhead Press', 'type': 'strength', 'sets': 5, 'reps': 5, 'weight': 50.0, 'rest_seconds': 180, 'equipment': ['barbell'], 'target_muscle_groups': ['shoulders', 'triceps']},
            {'name': 'Close-Grip Bench Press', 'type': 'strength', 'sets': 3, 'reps': 8, 'weight': 60.0, 'rest_seconds': 120, 'equipment': ['barbell'], 'target_muscle_groups': ['triceps', 'chest']},
            {'name': 'Dips', 'type': 'strength', 'sets': 3, 'reps': 10, 'weight': None, 'rest_seconds': 90, 'equipment': [], 'target_muscle_groups': ['triceps', 'chest']},
        ],
        'pull': [
            {'name': 'Deadlift', 'type': 'strength', 'sets': 5, 'reps': 3, 'weight': 120.0, 'rest_seconds': 240, 'equipment': ['barbell'], 'target_muscle_groups': ['back', 'hamstrings']},
            {'name': 'Barbell Rows', 'type': 'strength', 'sets': 5, 'reps': 5, 'weight': 70.0, 'rest_seconds': 180, 'equipment': ['barbell'], 'target_muscle_groups': ['back', 'biceps']},
            {'name': 'Weighted Pull-ups', 'type': 'strength', 'sets': 3, 'reps': 6, 'weight': 10.0, 'rest_seconds': 120, 'equipment': ['pull_up_bar'], 'target_muscle_groups': ['back', 'biceps']},
        ],
        'legs': [
            {'name': 'Back Squat', 'type': 'strength', 'sets': 5, 'reps': 5, 'weight': 100.0, 'rest_seconds': 240, 'equipment': ['barbell'], 'target_muscle_groups': ['quads', 'glutes']},
            {'name': 'Front Squat', 'type': 'strength', 'sets': 3, 'reps': 5, 'weight': 70.0, 'rest_seconds': 180, 'equipment': ['barbell'], 'target_muscle_groups': ['quads']},
            {'name': 'Romanian Deadlift', 'type': 'strength', 'sets': 4, 'reps': 6, 'weight': 80.0, 'rest_seconds': 120, 'equipment': ['barbell'], 'target_muscle_groups': ['hamstrings', 'glutes']},
        ],
    },
    'endurance': {
        'run': [
            {'name': 'Steady-State Run', 'type': 'cardio', 'sets': None, 'reps': None, 'weight': None, 'duration_minutes': 30.0, 'intensity': 6, 'rest_seconds': None, 'equipment': ['treadmill'], 'target_muscle_groups': ['legs', 'cardiovascular']},
            {'name': 'Tempo Run', 'type': 'cardio', 'sets': None, 'reps': None, 'weight': None, 'duration_minutes': 20.0, 'intensity': 8, 'rest_seconds': None, 'equipment': ['treadmill'], 'target_muscle_groups': ['legs', 'cardiovascular']},
        ],
        'cross': [
            {'name': 'Cycling', 'type': 'cardio', 'sets': None, 'reps': None, 'weight': None, 'duration_minutes': 40.0, 'intensity': 6, 'rest_seconds': None, 'equipment': ['stationary_bike'], 'target_muscle_groups': ['legs', 'cardiovascular']},
            {'name': 'Jump Rope Intervals', 'type': 'cardio', 'sets': 8, 'reps': None, 'duration_minutes': 2.0, 'intensity': 8, 'rest_seconds': 60, 'equipment': [], 'target_muscle_groups': ['full body']},
            {'name': 'Bodyweight Lunges', 'type': 'strength', 'sets': 3, 'reps': 20, 'weight': None, 'rest_seconds': 60, 'equipment': [], 'target_muscle_groups': ['legs']},
        ],
    },
    'general_fitness': {
        'full_body': [
            {'name': 'Push-ups', 'type': 'strength', 'sets': 3, 'reps': 12, 'weight': None, 'rest_seconds': 60, 'equipment': [], 'target_muscle_groups': ['chest', 'triceps']},
            {'name': 'Bodyweight Squats', 'type': 'strength', 'sets': 3, 'reps': 15, 'weight': None, 'rest_seconds': 60, 'equipment': [], 'target_muscle_groups': ['legs']},
            {'name': 'Dumbbell Rows', 'type': 'strength', 'sets': 3, 'reps': 12, 'weight': 16.0, 'rest_seconds': 60, 'equipment': ['dumbbell'], 'target_muscle_groups': ['back', 'biceps']},
            {'name': 'Plank', 'type': 'core', 'sets': 3, 'reps': None, 'duration_minutes': 1.0, 'intensity': 6, 'rest_seconds': 45, 'equipment': [], 'target_muscle_groups': ['core']},
            {'name': 'Dumbbell Shoulder Press', 'type': 'strength', 'sets': 3, 'reps': 10, 'weight': 12.0, 'rest_seconds': 60, 'equipment': ['dumbbell'], 'target_muscle_groups': ['shoulders']},
        ],
        'cardio': [
            {'name': 'Treadmill Jog', 'type': 'cardio', 'sets': None, 'reps': None, 'weight': None, 'duration_minutes': 25.0, 'intensity': 6, 'rest_seconds': None, 'equipment': ['treadmill'], 'target_muscle_groups': ['legs', 'cardiovascular']},
            {'name': 'Jumping Jacks', 'type': 'cardio', 'sets': 3, 'reps': None, 'duration_minutes': 3.0, 'intensity': 6, 'rest_seconds': 60, 'equipment': [], 'target_muscle_groups': ['full body']},
            {'name': 'Bicycle Crunches', 'type': 'core', 'sets': 3, 'reps': 20, 'weight': None, 'rest_seconds': 30, 'equipment': [], 'target_muscle_groups': ['core']},
        ],
    },
    'abs': {
        'core_abs': [
            {'name': 'Hanging Leg Raises', 'type': 'core', 'sets': 3, 'reps': 12, 'weight': None, 'rest_seconds': 60, 'equipment': ['pull_up_bar'], 'target_muscle_groups': ['core', 'abs']},
            {'name': 'Cable Crunches', 'type': 'core', 'sets': 3, 'reps': 15, 'weight': 20.0, 'rest_seconds': 45, 'equipment': ['cable_machine'], 'target_muscle_groups': ['core', 'abs']},
            {'name': 'Russian Twists', 'type': 'core', 'sets': 3, 'reps': 20, 'weight': 10.0, 'rest_seconds': 45, 'equipment': ['dumbbell'], 'target_muscle_groups': ['core', 'obliques']},
            {'name': 'Ab Wheel Rollouts', 'type': 'core', 'sets': 3, 'reps': 10, 'weight': None, 'rest_seconds': 60, 'equipment': [], 'target_muscle_groups': ['core', 'abs']},
            {'name': 'Plank', 'type': 'core', 'sets': 3, 'reps': None, 'duration_minutes': 1.0, 'intensity': 7, 'rest_seconds': 45, 'equipment': [], 'target_muscle_groups': ['core']},
        ],
        'core_cardio': [
            {'name': 'Mountain Climbers', 'type': 'cardio', 'sets': 3, 'reps': 20, 'weight': None, 'rest_seconds': 30, 'equipment': [], 'target_muscle_groups': ['core', 'shoulders']},
            {'name': 'Plank Jacks', 'type': 'cardio', 'sets': 3, 'reps': None, 'duration_minutes': 1.0, 'intensity': 7, 'rest_seconds': 30, 'equipment': [], 'target_muscle_groups': ['core', 'legs']},
            {'name': 'High Knees', 'type': 'cardio', 'sets': 3, 'reps': None, 'duration_minutes': 1.0, 'intensity': 8, 'rest_seconds': 30, 'equipment': [], 'target_muscle_groups': ['legs', 'cardiovascular']},
            {'name': 'Burpees', 'type': 'strength', 'sets': 3, 'reps': 12, 'weight': None, 'rest_seconds': 45, 'equipment': [], 'target_muscle_groups': ['full body']},
        ],
    },
    'chest': {
        'chest_strength': [
            {'name': 'Flat Barbell Bench Press', 'type': 'strength', 'sets': 4, 'reps': 6, 'weight': 70.0, 'rest_seconds': 120, 'equipment': ['barbell'], 'target_muscle_groups': ['chest', 'triceps']},
            {'name': 'Incline Barbell Bench Press', 'type': 'strength', 'sets': 4, 'reps': 8, 'weight': 55.0, 'rest_seconds': 90, 'equipment': ['barbell'], 'target_muscle_groups': ['chest', 'shoulders']},
            {'name': 'Chest Dips', 'type': 'strength', 'sets': 3, 'reps': 8, 'weight': None, 'rest_seconds': 90, 'equipment': [], 'target_muscle_groups': ['chest', 'triceps']},
            {'name': 'Push-ups', 'type': 'strength', 'sets': 3, 'reps': 20, 'weight': None, 'rest_seconds': 60, 'equipment': [], 'target_muscle_groups': ['chest', 'triceps']},
        ],
        'chest_hypertrophy': [
            {'name': 'Incline Dumbbell Press', 'type': 'strength', 'sets': 3, 'reps': 10, 'weight': 24.0, 'rest_seconds': 75, 'equipment': ['dumbbell'], 'target_muscle_groups': ['chest', 'shoulders']},
            {'name': 'Flat Dumbbell Flyes', 'type': 'strength', 'sets': 3, 'reps': 12, 'weight': 14.0, 'rest_seconds': 60, 'equipment': ['dumbbell'], 'target_muscle_groups': ['chest']},
            {'name': 'Cable Chest Press', 'type': 'strength', 'sets': 3, 'reps': 12, 'weight': 25.0, 'rest_seconds': 60, 'equipment': ['cable_machine'], 'target_muscle_groups': ['chest', 'triceps']},
            {'name': 'Pec Dec Flyes', 'type': 'strength', 'sets': 3, 'reps': 15, 'weight': 40.0, 'rest_seconds': 60, 'equipment': [], 'target_muscle_groups': ['chest']},
        ],
    },
    'back': {
        'back_thickness': [
            {'name': 'Deadlift', 'type': 'strength', 'sets': 4, 'reps': 5, 'weight': 100.0, 'rest_seconds': 150, 'equipment': ['barbell'], 'target_muscle_groups': ['back', 'hamstrings', 'glutes']},
            {'name': 'Bent-Over Barbell Rows', 'type': 'strength', 'sets': 4, 'reps': 8, 'weight': 60.0, 'rest_seconds': 90, 'equipment': ['barbell'], 'target_muscle_groups': ['back', 'biceps']},
            {'name': 'One-Arm Dumbbell Rows', 'type': 'strength', 'sets': 3, 'reps': 10, 'weight': 22.0, 'rest_seconds': 60, 'equipment': ['dumbbell'], 'target_muscle_groups': ['back', 'biceps']},
            {'name': 'T-Bar Rows', 'type': 'strength', 'sets': 3, 'reps': 10, 'weight': 45.0, 'rest_seconds': 75, 'equipment': ['barbell'], 'target_muscle_groups': ['back', 'biceps']},
        ],
        'back_width': [
            {'name': 'Wide-Grip Pull-ups', 'type': 'strength', 'sets': 4, 'reps': 8, 'weight': None, 'rest_seconds': 90, 'equipment': ['pull_up_bar'], 'target_muscle_groups': ['back', 'biceps']},
            {'name': 'Lat Pulldowns', 'type': 'strength', 'sets': 3, 'reps': 10, 'weight': 50.0, 'rest_seconds': 75, 'equipment': ['cable_machine'], 'target_muscle_groups': ['back', 'biceps']},
            {'name': 'Straight-Arm Cable Pullovers', 'type': 'strength', 'sets': 3, 'reps': 12, 'weight': 20.0, 'rest_seconds': 60, 'equipment': ['cable_machine'], 'target_muscle_groups': ['back', 'lats']},
            {'name': 'Underhand Lat Pulldowns', 'type': 'strength', 'sets': 3, 'reps': 12, 'weight': 45.0, 'rest_seconds': 60, 'equipment': ['cable_machine'], 'target_muscle_groups': ['back', 'biceps']},
        ],
    },
    'arms': {
        'biceps': [
            {'name': 'Standing Barbell Curls', 'type': 'strength', 'sets': 4, 'reps': 10, 'weight': 30.0, 'rest_seconds': 75, 'equipment': ['barbell'], 'target_muscle_groups': ['biceps']},
            {'name': 'Incline Dumbbell Curls', 'type': 'strength', 'sets': 3, 'reps': 12, 'weight': 12.0, 'rest_seconds': 60, 'equipment': ['dumbbell'], 'target_muscle_groups': ['biceps']},
            {'name': 'Hammer Curls', 'type': 'strength', 'sets': 3, 'reps': 12, 'weight': 14.0, 'rest_seconds': 60, 'equipment': ['dumbbell'], 'target_muscle_groups': ['biceps', 'forearms']},
            {'name': 'Concentration Curls', 'type': 'strength', 'sets': 3, 'reps': 15, 'weight': 10.0, 'rest_seconds': 45, 'equipment': ['dumbbell'], 'target_muscle_groups': ['biceps']},
        ],
        'triceps': [
            {'name': 'Close-Grip Bench Press', 'type': 'strength', 'sets': 4, 'reps': 8, 'weight': 50.0, 'rest_seconds': 90, 'equipment': ['barbell'], 'target_muscle_groups': ['triceps', 'chest']},
            {'name': 'Overhead Tricep Extensions', 'type': 'strength', 'sets': 3, 'reps': 12, 'weight': 16.0, 'rest_seconds': 60, 'equipment': ['dumbbell'], 'target_muscle_groups': ['triceps']},
            {'name': 'Cable Tricep Pushdowns', 'type': 'strength', 'sets': 3, 'reps': 15, 'weight': 20.0, 'rest_seconds': 45, 'equipment': ['cable_machine'], 'target_muscle_groups': ['triceps']},
            {'name': 'Skull Crushers', 'type': 'strength', 'sets': 3, 'reps': 12, 'weight': 24.0, 'rest_seconds': 60, 'equipment': ['barbell'], 'target_muscle_groups': ['triceps']},
        ],
        'arms_pump': [
            {'name': 'Chin-ups', 'type': 'strength', 'sets': 3, 'reps': 8, 'weight': None, 'rest_seconds': 90, 'equipment': ['pull_up_bar'], 'target_muscle_groups': ['biceps', 'back']},
            {'name': 'Dips', 'type': 'strength', 'sets': 3, 'reps': 10, 'weight': None, 'rest_seconds': 90, 'equipment': [], 'target_muscle_groups': ['triceps', 'chest']},
            {'name': 'Preacher Curls', 'type': 'strength', 'sets': 3, 'reps': 12, 'weight': 25.0, 'rest_seconds': 60, 'equipment': ['barbell'], 'target_muscle_groups': ['biceps']},
            {'name': 'Overhead Rope Extensions', 'type': 'strength', 'sets': 3, 'reps': 15, 'weight': 15.0, 'rest_seconds': 45, 'equipment': ['cable_machine'], 'target_muscle_groups': ['triceps']},
        ],
    },
    'shoulders': {
        'shoulder_press': [
            {'name': 'Overhead Barbell Press', 'type': 'strength', 'sets': 4, 'reps': 6, 'weight': 40.0, 'rest_seconds': 120, 'equipment': ['barbell'], 'target_muscle_groups': ['shoulders', 'triceps']},
            {'name': 'Seated Dumbbell Press', 'type': 'strength', 'sets': 3, 'reps': 10, 'weight': 16.0, 'rest_seconds': 75, 'equipment': ['dumbbell'], 'target_muscle_groups': ['shoulders', 'triceps']},
            {'name': 'Arnold Press', 'type': 'strength', 'sets': 3, 'reps': 12, 'weight': 14.0, 'rest_seconds': 75, 'equipment': ['dumbbell'], 'target_muscle_groups': ['shoulders', 'triceps']},
        ],
        'shoulder_isolation': [
            {'name': 'Dumbbell Lateral Raises', 'type': 'strength', 'sets': 4, 'reps': 15, 'weight': 8.0, 'rest_seconds': 45, 'equipment': ['dumbbell'], 'target_muscle_groups': ['shoulders']},
            {'name': 'Cable Lateral Raises', 'type': 'strength', 'sets': 3, 'reps': 15, 'weight': 10.0, 'rest_seconds': 45, 'equipment': ['cable_machine'], 'target_muscle_groups': ['shoulders']},
            {'name': 'Rear Delt Face Pulls', 'type': 'strength', 'sets': 3, 'reps': 15, 'weight': 20.0, 'rest_seconds': 60, 'equipment': ['cable_machine'], 'target_muscle_groups': ['shoulders', 'back']},
            {'name': 'Rear Delt Flyes', 'type': 'strength', 'sets': 3, 'reps': 15, 'weight': 8.0, 'rest_seconds': 45, 'equipment': ['dumbbell'], 'target_muscle_groups': ['shoulders']},
            {'name': 'Dumbbell Front Raises', 'type': 'strength', 'sets': 3, 'reps': 12, 'weight': 10.0, 'rest_seconds': 45, 'equipment': ['dumbbell'], 'target_muscle_groups': ['shoulders']},
        ],
    },
    'legs_focus': {
        'quads': [
            {'name': 'Barbell Back Squats', 'type': 'strength', 'sets': 4, 'reps': 8, 'weight': 80.0, 'rest_seconds': 120, 'equipment': ['barbell'], 'target_muscle_groups': ['quads', 'glutes']},
            {'name': 'Leg Press', 'type': 'strength', 'sets': 3, 'reps': 12, 'weight': 120.0, 'rest_seconds': 90, 'equipment': [], 'target_muscle_groups': ['quads', 'glutes']},
            {'name': 'Leg Extensions', 'type': 'strength', 'sets': 3, 'reps': 15, 'weight': 40.0, 'rest_seconds': 60, 'equipment': [], 'target_muscle_groups': ['quads']},
            {'name': 'Goblet Squats', 'type': 'strength', 'sets': 3, 'reps': 12, 'weight': 20.0, 'rest_seconds': 60, 'equipment': ['dumbbell'], 'target_muscle_groups': ['quads', 'glutes']},
        ],
        'hamstrings': [
            {'name': 'Romanian Deadlifts', 'type': 'strength', 'sets': 4, 'reps': 10, 'weight': 60.0, 'rest_seconds': 90, 'equipment': ['barbell'], 'target_muscle_groups': ['hamstrings', 'glutes']},
            {'name': 'Lying Leg Curls', 'type': 'strength', 'sets': 3, 'reps': 12, 'weight': 30.0, 'rest_seconds': 60, 'equipment': [], 'target_muscle_groups': ['hamstrings']},
            {'name': 'Seated Leg Curls', 'type': 'strength', 'sets': 3, 'reps': 12, 'weight': 35.0, 'rest_seconds': 60, 'equipment': [], 'target_muscle_groups': ['hamstrings']},
            {'name': 'Hip Thrusts', 'type': 'strength', 'sets': 3, 'reps': 10, 'weight': 60.0, 'rest_seconds': 90, 'equipment': ['barbell'], 'target_muscle_groups': ['glutes', 'hamstrings']},
        ],
        'legs_full': [
            {'name': 'Walking Lunges', 'type': 'strength', 'sets': 3, 'reps': 12, 'weight': 16.0, 'rest_seconds': 60, 'equipment': ['dumbbell'], 'target_muscle_groups': ['quads', 'glutes']},
            {'name': 'Bulgarian Split Squats', 'type': 'strength', 'sets': 3, 'reps': 10, 'weight': 12.0, 'rest_seconds': 60, 'equipment': ['dumbbell'], 'target_muscle_groups': ['quads', 'glutes']},
            {'name': 'Standing Calf Raises', 'type': 'strength', 'sets': 4, 'reps': 20, 'weight': None, 'rest_seconds': 45, 'equipment': [], 'target_muscle_groups': ['calves']},
            {'name': 'Seated Calf Raises', 'type': 'strength', 'sets': 3, 'reps': 20, 'weight': 20.0, 'rest_seconds': 45, 'equipment': [], 'target_muscle_groups': ['calves']},
        ],
    },
}

EXPERIENCE_WEIGHT_MULTIPLIER = {'beginner': 0.7, 'intermediate': 1.0, 'advanced': 1.3}

WEEK_FOCUS_PLANS = {
    'muscle_gain': ['push', 'pull', 'legs', 'push', 'pull', 'legs', 'rest'],
    'strength': ['push', 'legs', 'pull', 'push', 'legs', 'pull', 'rest'],
    'fat_loss': ['hiit', 'circuit', 'hiit', 'circuit', 'hiit', 'circuit', 'rest'],
    'endurance': ['run', 'cross', 'run', 'cross', 'run', 'cross', 'rest'],
    'general_fitness': ['full_body', 'cardio', 'full_body', 'cardio', 'full_body', 'rest', 'rest'],
    'abs': ['core_abs', 'core_cardio', 'core_abs', 'core_cardio', 'core_abs', 'rest', 'rest'],
    'chest': ['chest_strength', 'chest_hypertrophy', 'chest_strength', 'chest_hypertrophy', 'chest_strength', 'rest', 'rest'],
    'back': ['back_thickness', 'back_width', 'back_thickness', 'back_width', 'back_thickness', 'rest', 'rest'],
    'arms': ['biceps', 'triceps', 'biceps', 'triceps', 'arms_pump', 'rest', 'rest'],
    'shoulders': ['shoulder_press', 'shoulder_isolation', 'shoulder_press', 'shoulder_isolation', 'shoulder_press', 'rest', 'rest'],
    'legs_focus': ['quads', 'hamstrings', 'quads', 'hamstrings', 'legs_full', 'rest', 'rest'],
}

DAY_NAMES = ['monday', 'tuesday', 'wednesday', 'thursday', 'friday', 'saturday', 'sunday']

def generate_plan_for_user(user, prefs):
    """Auto-generate a full workout plan based on preferences."""
    today = datetime.date.today()
    end_date = today + datetime.timedelta(weeks=prefs.plan_duration_weeks)
    goal_display = prefs.get_training_goal_display()

    plan = WorkoutPlan.objects.create(
        user=user,
        title=f"{goal_display} Plan — {prefs.get_experience_level_display()}",
        status='active',
        start_date=today,
        end_date=end_date,
        current_week_number=1,
        version=1,
    )

    goal = prefs.training_goal
    focus_rotation = WEEK_FOCUS_PLANS.get(goal, WEEK_FOCUS_PLANS['general_fitness'])
    ex_templates = EXERCISE_TEMPLATES.get(goal, EXERCISE_TEMPLATES['general_fitness'])
    weight_mult = EXPERIENCE_WEIGHT_MULTIPLIER.get(prefs.experience_level, 1.0)

    # Determine which days get workouts (first N days of week based on days_per_week)
    workout_days = min(prefs.days_per_week, 6)

    for week_num in range(1, prefs.plan_duration_weeks + 1):
        schedule = WeeklySchedule.objects.create(plan=plan, week_number=week_num)
        week_start = today + datetime.timedelta(weeks=week_num - 1)

        for day_idx in range(7):
            day_name = DAY_NAMES[day_idx]
            date = week_start + datetime.timedelta(days=day_idx)

            if day_idx >= workout_days:
                continue  # Rest day — skip creating DailyWorkout

            focus_key = focus_rotation[day_idx % len(focus_rotation)]
            if focus_key == 'rest':
                continue

            # Pick exercises for this focus
            exercises_data = ex_templates.get(focus_key, list(ex_templates.values())[0])

            daily = DailyWorkout.objects.create(
                weekly_schedule=schedule,
                date=date,
                day_name=day_name,
                focus=focus_key.replace('_', ' ').title(),
                estimated_duration_minutes=int(prefs.hours_per_day * 60),
                notes=f"Week {week_num} — {focus_key.replace('_', ' ').title()} session",
            )

            for order, ex_data in enumerate(exercises_data):
                weight = ex_data.get('weight')
                if weight:
                    weight = round(weight * weight_mult, 1)

                Exercise.objects.create(
                    daily_workout=daily,
                    name=ex_data['name'],
                    type=ex_data['type'],
                    sets=ex_data.get('sets'),
                    reps=ex_data.get('reps'),
                    weight=weight,
                    duration_minutes=ex_data.get('duration_minutes'),
                    intensity=ex_data.get('intensity'),
                    rest_seconds=ex_data.get('rest_seconds'),
                    order_index=order,
                    equipment=ex_data.get('equipment', []),
                    target_muscle_groups=ex_data.get('target_muscle_groups', []),
                )

    return plan


# ─── Public Views ────────────────────────────────────────────────────────────

def landing_page(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    return render(request, 'landing.html')


# ─── Auth Views ───────────────────────────────────────────────────────────────

def register_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, f"Welcome to WorkoutPro, {user.username}! Let's set up your profile.")
            return redirect('onboarding_profile')
    else:
        form = UserRegistrationForm()
    return render(request, 'auth/register.html', {'form': form})


def login_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, f"Welcome back, {user.username}! 💪")
            return redirect('dashboard')
        else:
            messages.error(request, 'Invalid username or password.')
    else:
        form = AuthenticationForm()
    return render(request, 'auth/login.html', {'form': form})


def logout_view(request):
    logout(request)
    messages.info(request, 'You have been logged out. Keep pushing! 🔥')
    return redirect('landing')


# ─── Onboarding Views ─────────────────────────────────────────────────────────

@login_required
def onboarding_profile(request):
    # If already has profile and preferences, go to dashboard
    try:
        profile = request.user.profile
        try:
            prefs = request.user.preferences
            if request.user.plans.filter(status='active').exists():
                return redirect('dashboard')
        except WorkoutPreferences.DoesNotExist:
            pass
    except UserProfile.DoesNotExist:
        profile = None

    if request.method == 'POST':
        form = UserProfileForm(request.POST, instance=profile)
        if form.is_valid():
            p = form.save(commit=False)
            p.user = request.user
            p.save()
            messages.success(request, 'Profile saved! Now let\'s customize your workout plan.')
            return redirect('onboarding_preferences')
    else:
        form = UserProfileForm(instance=profile)
    return render(request, 'onboarding/profile.html', {'form': form})


@login_required
def onboarding_preferences(request):
    try:
        prefs = request.user.preferences
    except WorkoutPreferences.DoesNotExist:
        prefs = None

    hours_choices = [
        ('0.5', '30 min'), ('0.75', '45 min'), ('1', '1 hour'),
        ('1.5', '1.5 hours'), ('2', '2 hours'),
    ]
    from workouts.forms import EQUIPMENT_CHOICES
    equipment_choices = EQUIPMENT_CHOICES

    if request.method == 'POST':
        form = WorkoutPreferencesForm(request.POST, instance=prefs)
        if form.is_valid():
            p = form.save(commit=False)
            p.user = request.user
            p.save()
            # Generate the workout plan
            plan = generate_plan_for_user(request.user, p)
            messages.success(request, 'Your plan has been generated! Time to get to work!')
            return redirect('dashboard')
    else:
        form = WorkoutPreferencesForm(instance=prefs)

    ctx = {
        'form': form,
        'hours_choices': hours_choices,
        'equipment_choices': equipment_choices,
    }
    return render(request, 'onboarding/preferences.html', ctx)


# ─── Dashboard Views ──────────────────────────────────────────────────────────

@login_required
def dashboard(request):
    # Check onboarding
    try:
        profile = request.user.profile
    except UserProfile.DoesNotExist:
        return redirect('onboarding_profile')
    try:
        prefs = request.user.preferences
    except WorkoutPreferences.DoesNotExist:
        return redirect('onboarding_preferences')

    plan = request.user.plans.filter(status='active').order_by('-created_at').first()
    if not plan:
        return redirect('onboarding_preferences')

    # Today's workout
    today = datetime.date.today()
    today_name = today.strftime('%A').lower()
    today_workout = DailyWorkout.objects.filter(
        weekly_schedule__plan=plan,
        day_name=today_name,
        date__lte=today + datetime.timedelta(days=7),
    ).order_by('date').first()

    # Stats
    all_sessions = WorkoutSession.objects.filter(user=request.user)
    total_sessions = all_sessions.count()
    scores = SessionScore.objects.filter(session__user=request.user)
    avg_score = scores.aggregate(avg=Avg('final_score'))['avg'] or 0
    completed_sessions = all_sessions.filter(status='completed').count()
    adherence = round((completed_sessions / total_sessions * 100) if total_sessions > 0 else 0)

    # Streak
    streak = 0
    check_date = today
    while True:
        sess = all_sessions.filter(date=check_date, status='completed')
        if sess.exists():
            streak += 1
            check_date -= datetime.timedelta(days=1)
        else:
            break

    # Recent sessions
    recent_sessions = all_sessions.select_related('scheduled_workout', 'score').order_by('-date')[:5]

    # Score chart data (last 7 sessions)
    score_data_qs = scores.order_by('-session__date')[:7]
    score_labels = [str(s.session.date) for s in reversed(list(score_data_qs))]
    score_values = [round(s.final_score, 1) for s in reversed(list(score_data_qs))]

    # 1. Weekly Consistency Calendar (for active week)
    weekly_schedule = WeeklySchedule.objects.filter(plan=plan, week_number=plan.current_week_number).first()
    week_days = []
    days_order = ['monday', 'tuesday', 'wednesday', 'thursday', 'friday', 'saturday', 'sunday']
    
    if weekly_schedule:
        daily_workouts_dict = {dw.day_name: dw for dw in weekly_schedule.daily_workouts.all()}
        for day_name in days_order:
            workout = daily_workouts_dict.get(day_name)
            session = None
            if workout:
                session = WorkoutSession.objects.filter(scheduled_workout=workout).order_by('-date').first()
            
            status = 'unlogged'
            if session:
                status = session.status
            elif not workout:
                status = 'rest'
                
            week_days.append({
                'day_name': day_name,
                'display_name': day_name[:3].upper(),
                'workout': workout,
                'session': session,
                'status': status,
            })
    else:
        for day_name in days_order:
            week_days.append({
                'day_name': day_name,
                'display_name': day_name[:3].upper(),
                'workout': None,
                'session': None,
                'status': 'rest',
            })

    # 2. Nutrition Target Macros (from diet_data)
    from .diet_data import DIET_PLANS, DAILY_TARGETS
    
    veg_meals = DIET_PLANS.get('veg', {}).get('meals', [])
    veg_totals = {
        'calories': sum(m['primary']['calories'] for m in veg_meals),
        'protein': sum(m['primary']['protein'] for m in veg_meals),
        'carbs': sum(m['primary']['carbs'] for m in veg_meals),
        'fat': sum(m['primary']['fat'] for m in veg_meals),
        'fiber': sum(m['primary']['fiber'] for m in veg_meals),
    }
    
    nonveg_meals = DIET_PLANS.get('nonveg', {}).get('meals', [])
    nonveg_totals = {
        'calories': sum(m['primary']['calories'] for m in nonveg_meals),
        'protein': sum(m['primary']['protein'] for m in nonveg_meals),
        'carbs': sum(m['primary']['carbs'] for m in nonveg_meals),
        'fat': sum(m['primary']['fat'] for m in nonveg_meals),
        'fiber': sum(m['primary']['fiber'] for m in nonveg_meals),
    }

    # 3. Weight Goal Tracker
    current_w = profile.current_weight
    target_w = profile.target_weight or current_w
    if target_w < current_w:
        start_w = current_w + 5.0
    elif target_w > current_w:
        start_w = max(30.0, current_w - 5.0)
    else:
        start_w = current_w
        
    weight_progress = 0
    if start_w != target_w:
        weight_progress = round(abs(current_w - start_w) / abs(target_w - start_w) * 100)
        weight_progress = min(100, max(0, weight_progress))

    # 4. Latest Progress Photo
    latest_photo = ProgressPhoto.objects.filter(user=request.user).order_by('-date', '-created_at').first()

    # 5. Rule-based AI Insights Engine
    ai_insights = []
    goal = prefs.training_goal
    
    # Insight 1: Goal Specific coaching
    if goal in ['muscle_gain', 'strength']:
        ai_insights.append({
            'icon': '💪',
            'title': 'Progressive Overload Key',
            'text': 'To build muscle/strength, focus on increasing reps or weight by 1-2% when all sets are hit.',
            'badge': 'Training Goal'
        })
    elif goal == 'fat_loss':
        ai_insights.append({
            'icon': '🔥',
            'title': 'Keep Intensity High',
            'text': 'Keep rest intervals below 45 seconds during circuits to maintain an elevated heart rate.',
            'badge': 'Training Goal'
        })
    elif goal == 'abs':
        ai_insights.append({
            'icon': '🍫',
            'title': 'Core Bracing',
            'text': 'Focus on contracting your lower abs when doing hanging raises. Quality and control beat high reps!',
            'badge': 'Targeted Plan'
        })
    elif goal in ['chest', 'back', 'arms', 'shoulders', 'legs_focus']:
        ai_insights.append({
            'icon': '🎯',
            'title': 'Mind-Muscle Connection',
            'text': f"Squeeze the target {goal.replace('_focus','')} muscle groups at the peak of contraction for maximum fiber recruitment.",
            'badge': 'Targeted Plan'
        })
    else:
        ai_insights.append({
            'icon': '⚡',
            'title': 'Balanced Workouts',
            'text': 'A good mix of core, cardio, and strength training helps maintain functional mobility and heart health.',
            'badge': 'General Fitness'
        })

    # Insight 2: Performance stats coaching
    if streak >= 3:
        ai_insights.append({
            'icon': '🔥',
            'title': 'Consistency Champ!',
            'text': f"You have logged workouts {streak} days in a row! Momentum is everything for body recomposition.",
            'badge': 'Streak'
        })
    elif adherence >= 80:
        ai_insights.append({
            'icon': '📈',
            'title': 'High Adherence',
            'text': f"Outstanding adherence rate of {adherence}%. You are precisely on track to meet your targets.",
            'badge': 'Performance'
        })
    elif avg_score >= 80:
        ai_insights.append({
            'icon': '🏆',
            'title': 'Superb Execution',
            'text': f"Your average session score is {round(avg_score)}/100. Excellent form control and sets completed!",
            'badge': 'Form & Quality'
        })
    else:
        ai_insights.append({
            'icon': '💡',
            'title': 'Build the Habit',
            'text': 'Aim to log even partial sessions. Logging consistency builds long-term habits.',
            'badge': 'Consistency'
        })

    # Insight 3: Dynamic Health/Nutrition rotation
    day_tips = {
        0: ("🥦 Protein Target", "Aim for 1.6g to 2.2g of protein per kilogram of body weight to optimally support muscle repair."),
        1: ("💧 Hydration Multiplier", "Dehydration drop fitness performance by 15%. Keep a water bottle handy and aim for 3+ liters."),
        2: ("🧘 Recovery Focus", "Sleep is where the magic happens. Aim for 7-8 hours of quality sleep to let muscle tissue rebuild."),
        3: ("🔋 Active Recovery", "Try a light walk or deep stretching to improve blood flow and reduce soreness."),
        4: ("🥗 Pre-Workout Fuel", "Eat complex carbs (like oatmeal or bananas) 60-90 minutes before your workout for sustained energy."),
        5: ("⚖️ Weight Metrics Check", "Weight fluctuates daily based on water and salt intake. Focus on weekly average trends instead."),
        6: ("🎯 Prep for Success", "Plan your workout schedule and prep your meals for the upcoming week to save time and stay disciplined.")
    }
    tip_title, tip_text = day_tips[datetime.date.today().weekday()]
    ai_insights.append({
        'icon': '🌱',
        'title': tip_title,
        'text': tip_text,
        'badge': 'Health Tip'
    })

    context = {
        'plan': plan,
        'today_workout': today_workout,
        'total_sessions': total_sessions,
        'avg_score': round(avg_score, 1),
        'streak': streak,
        'adherence': adherence,
        'recent_sessions': recent_sessions,
        'score_labels': json.dumps(score_labels),
        'score_values': json.dumps(score_values),
        
        # New Context variables
        'week_days': week_days,
        'veg_totals_json': json.dumps(veg_totals),
        'nonveg_totals_json': json.dumps(nonveg_totals),
        'start_weight': round(start_w, 1),
        'current_weight': round(current_w, 1),
        'target_weight': round(target_w, 1),
        'weight_progress': weight_progress,
        'latest_photo': latest_photo,
        'ai_insights': ai_insights,
    }
    return render(request, 'dashboard/index.html', context)


@login_required
def plan_detail(request, plan_id):
    plan = get_object_or_404(WorkoutPlan, id=plan_id, user=request.user)
    weeks = plan.weeks.prefetch_related('daily_workouts__exercises').all()
    context = {'plan': plan, 'weeks': weeks}
    return render(request, 'dashboard/plan_detail.html', context)


@login_required
def daily_workout_detail(request, workout_id):
    workout = get_object_or_404(DailyWorkout, id=workout_id, weekly_schedule__plan__user=request.user)
    context = {'workout': workout}
    return render(request, 'dashboard/daily_workout.html', context)


@login_required
def log_workout(request, workout_id):
    workout = get_object_or_404(DailyWorkout, id=workout_id, weekly_schedule__plan__user=request.user)
    plan = workout.weekly_schedule.plan
    exercises = workout.exercises.all()

    if request.method == 'POST':
        status = request.POST.get('status', 'completed')
        session = WorkoutSession.objects.create(
            user=request.user,
            plan=plan,
            scheduled_workout=workout,
            date=datetime.date.today(),
            status=status,
        )

        for idx, exercise in enumerate(exercises):
            was_skipped = request.POST.get(f'skip_{idx}') == 'on'
            entry = ActualExerciseEntry(
                session=session,
                exercise_name=exercise.name,
                type=exercise.type,
                was_skipped=was_skipped,
                notes=request.POST.get(f'notes_{idx}', ''),
            )
            if not was_skipped:
                sets_val = request.POST.get(f'sets_{idx}')
                reps_val = request.POST.get(f'reps_{idx}')
                weight_val = request.POST.get(f'weight_{idx}')
                duration_val = request.POST.get(f'duration_{idx}')
                intensity_val = request.POST.get(f'intensity_{idx}')
                entry.sets_completed = int(sets_val) if sets_val else None
                entry.reps_completed = int(reps_val) if reps_val else None
                entry.weight_used = float(weight_val) if weight_val else None
                entry.duration_minutes = float(duration_val) if duration_val else None
                entry.intensity = int(intensity_val) if intensity_val else None
            entry.save()

        calculate_session_score(session)
        score = session.score.final_score if hasattr(session, 'score') else 0
        messages.success(request, f'Workout logged! Your score: {round(score)}/100 🏆')
        return redirect('dashboard')

    status_choices = [('completed', 'Completed'), ('partial', 'Partial'), ('skipped', 'Skipped')]
    context = {'workout': workout, 'exercises': exercises, 'status_choices': status_choices}
    return render(request, 'dashboard/log_workout.html', context)


@login_required
def progress_view(request):
    scores = SessionScore.objects.filter(
        session__user=request.user
    ).select_related('session').order_by('session__date')

    overall_score = round(scores.aggregate(avg=Avg('final_score'))['avg'] or 0, 1)
    completion_avg = round(scores.aggregate(avg=Avg('completion_score'))['avg'] or 0, 1)
    volume_avg = round(scores.aggregate(avg=Avg('volume_score'))['avg'] or 0, 1)
    intensity_avg = round(scores.aggregate(avg=Avg('intensity_score'))['avg'] or 0, 1)
    consistency_avg = round(scores.aggregate(avg=Avg('consistency_score'))['avg'] or 0, 1)

    score_history = {
        'labels': [str(s.session.date) for s in scores],
        'values': [round(s.final_score, 1) for s in scores],
    }
    volume_history = {
        'labels': [str(s.session.date) for s in scores],
        'completion': [round(s.completion_score, 1) for s in scores],
        'volume': [round(s.volume_score, 1) for s in scores],
    }

    # Adherence calendar last 30 days
    today = datetime.date.today()
    calendar_days = []
    for i in range(29, -1, -1):
        day = today - datetime.timedelta(days=i)
        sess = WorkoutSession.objects.filter(user=request.user, date=day).first()
        calendar_days.append({
            'date': day,
            'status': sess.status if sess else 'none',
        })

    context = {
        'overall_score': overall_score,
        'completion_avg': completion_avg,
        'volume_avg': volume_avg,
        'intensity_avg': intensity_avg,
        'consistency_avg': consistency_avg,
        'score_history': json.dumps(score_history),
        'volume_history': json.dumps(volume_history),
        'calendar_days': calendar_days,
    }
    return render(request, 'dashboard/progress.html', context)


@login_required
def session_history(request):
    status_filter = request.GET.get('status', 'all')
    sessions = WorkoutSession.objects.filter(user=request.user).select_related(
        'scheduled_workout', 'score'
    ).prefetch_related('entries').order_by('-date')

    if status_filter != 'all':
        sessions = sessions.filter(status=status_filter)

    filter_options = [
        ('all', 'All', '📋'),
        ('completed', 'Completed', '✅'),
        ('partial', 'Partial', '⚡'),
        ('skipped', 'Skipped', '❌'),
    ]
    context = {'sessions': sessions, 'status_filter': status_filter, 'filter_options': filter_options}
    return render(request, 'dashboard/history.html', context)


@login_required
def weekly_review(request, plan_id, week_number):
    plan = get_object_or_404(WorkoutPlan, id=plan_id, user=request.user)
    report = WeeklyPerformanceReport.objects.filter(
        plan=plan, week_number=week_number
    ).first()

    if not report:
        report = generate_weekly_report(request.user, plan, week_number)

    improvements = Improvement.objects.filter(
        plan=plan, week_number=week_number
    ).order_by('-priority')

    total_plan_weeks = plan.weeks.count()
    prev_week = week_number - 1 if week_number > 1 else None
    next_week = week_number + 1 if week_number < total_plan_weeks else None

    context = {
        'plan': plan,
        'report': report,
        'improvements': improvements,
        'week_number': week_number,
        'prev_week': prev_week,
        'next_week': next_week,
    }
    return render(request, 'dashboard/weekly_review.html', context)


# ─── Exercise Library ─────────────────────────────────────────────────────────

# Full curated exercise database with YouTube video IDs
EXERCISE_DATABASE = {
    'push': [
        {
            'name': 'Bench Press',
            'muscles': ['Chest', 'Triceps', 'Front Delts'],
            'difficulty': 'Intermediate',
            'sets': '3–5', 'reps': '5–12',
            'equipment': 'Barbell',
            'description': 'The king of chest exercises. Lie flat, lower the bar to your chest with control, then press explosively.',
            'tips': ['Keep feet flat on floor', 'Retract and depress shoulder blades', 'Bar path should be slightly diagonal', 'Don\'t bounce off chest'],
            'youtube_id': 'rT7DgCr-3pg',
            'category': 'push', 'emoji': '🏋️',
        },
        {
            'name': 'Overhead Press',
            'muscles': ['Shoulders', 'Triceps', 'Upper Chest'],
            'difficulty': 'Intermediate',
            'sets': '3–4', 'reps': '6–10',
            'equipment': 'Barbell / Dumbbell',
            'description': 'A vertical press that builds strong, wide shoulders. Press from collarbone level to full lockout overhead.',
            'tips': ['Brace your core tight', 'Don\'t hyperextend lower back', 'Full lockout at top', 'Keep wrists straight'],
            'youtube_id': 'F3QY5vMz_6I',
            'category': 'push', 'emoji': '💪',
        },
        {
            'name': 'Incline Dumbbell Press',
            'muscles': ['Upper Chest', 'Front Delts', 'Triceps'],
            'difficulty': 'Beginner',
            'sets': '3–4', 'reps': '8–15',
            'equipment': 'Dumbbells',
            'description': 'Targets the often-underdeveloped upper chest. Set bench to 30–45° and press dumbbells with a neutral grip path.',
            'tips': ['Keep elbows at 45° to torso', 'Full stretch at bottom', 'Squeeze at top', 'Control the negative'],
            'youtube_id': 'DbFgADa2PL8',
            'category': 'push', 'emoji': '🔺',
        },
        {
            'name': 'Tricep Dips',
            'muscles': ['Triceps', 'Chest', 'Front Delts'],
            'difficulty': 'Beginner',
            'sets': '3', 'reps': '8–15',
            'equipment': 'Bodyweight / Weighted',
            'description': 'A compound bodyweight movement that heavily loads the triceps. Lean forward slightly for more chest involvement.',
            'tips': ['Lower until upper arms are parallel', 'Keep elbows from flaring wide', 'Add weight when easy', 'Don\'t shrug shoulders up'],
            'youtube_id': 'wjUmnZH528Y',
            'category': 'push', 'emoji': '⬇️',
        },
        {
            'name': 'Lateral Raises',
            'muscles': ['Side Delts', 'Traps'],
            'difficulty': 'Beginner',
            'sets': '3–4', 'reps': '12–20',
            'equipment': 'Dumbbells',
            'description': 'Isolates the medial deltoid for wide, capped shoulders. Raise arms to shoulder height with a slight forward lean.',
            'tips': ['Lead with elbows not hands', 'Slight bend in elbow', 'Don\'t swing the weight', 'Control the descent'],
            'youtube_id': 'XPPfnSEATJA',
            'category': 'push', 'emoji': '↔️',
        },
        {
            'name': 'Push-ups',
            'muscles': ['Chest', 'Triceps', 'Core', 'Shoulders'],
            'difficulty': 'Beginner',
            'sets': '3–4', 'reps': '10–25',
            'equipment': 'Bodyweight',
            'description': 'The most accessible chest exercise. Maintain a rigid plank position throughout the movement.',
            'tips': ['Hands shoulder-width apart', 'Elbows at 45°', 'Touch chest to floor', 'Keep hips level with body'],
            'youtube_id': '0pkjOk0EiAk',
            'category': 'push', 'emoji': '⬆️',
        },
    ],
    'pull': [
        {
            'name': 'Deadlift',
            'muscles': ['Lower Back', 'Hamstrings', 'Glutes', 'Traps', 'Lats'],
            'difficulty': 'Advanced',
            'sets': '3–5', 'reps': '3–8',
            'equipment': 'Barbell',
            'description': 'The ultimate full-body strength exercise. Hip hinge to grab bar, brace core, then drive hips forward to stand.',
            'tips': ['Bar stays over mid-foot', 'Hips don\'t shoot up first', 'Brace like you\'re about to get punched', 'Drive floor away, don\'t pull bar up'],
            'youtube_id': 'op9kVnSso6Q',
            'category': 'pull', 'emoji': '⚡',
        },
        {
            'name': 'Barbell Rows',
            'muscles': ['Lats', 'Rhomboids', 'Biceps', 'Rear Delts'],
            'difficulty': 'Intermediate',
            'sets': '3–4', 'reps': '6–12',
            'equipment': 'Barbell',
            'description': 'A horizontal pull that builds a thick, wide back. Hinge at the hips and row the bar to your lower chest.',
            'tips': ['Keep back roughly parallel to floor', 'Row to lower chest not stomach', 'Lead with elbows', 'Full ROM — let shoulders protract at bottom'],
            'youtube_id': '9efgcAjQe7E',
            'category': 'pull', 'emoji': '🔙',
        },
        {
            'name': 'Pull-ups',
            'muscles': ['Lats', 'Biceps', 'Rear Delts', 'Core'],
            'difficulty': 'Intermediate',
            'sets': '3–4', 'reps': '5–12',
            'equipment': 'Pull-up Bar',
            'description': 'The gold standard back exercise. Hang from a bar and pull your chest to it, focusing on lat engagement.',
            'tips': ['Start from dead hang', 'Depress shoulders before pulling', 'Pull elbows to hips', 'Avoid kipping unless for conditioning'],
            'youtube_id': 'eGo4IYlbE5g',
            'category': 'pull', 'emoji': '⬆️',
        },
        {
            'name': 'Dumbbell Curls',
            'muscles': ['Biceps', 'Brachialis', 'Forearms'],
            'difficulty': 'Beginner',
            'sets': '3–4', 'reps': '10–15',
            'equipment': 'Dumbbells',
            'description': 'The classic bicep builder. Curl with full supination at the top for maximum peak contraction.',
            'tips': ['Don\'t swing at the top', 'Full extension at bottom', 'Supinate at the top', 'Both arms simultaneously or alternating'],
            'youtube_id': 'ykJmrZ5v0Oo',
            'category': 'pull', 'emoji': '💪',
        },
        {
            'name': 'Face Pulls',
            'muscles': ['Rear Delts', 'External Rotators', 'Traps'],
            'difficulty': 'Beginner',
            'sets': '3–4', 'reps': '15–20',
            'equipment': 'Cable Machine',
            'description': 'Essential for shoulder health. Pull the rope to your face level while rotating hands outward.',
            'tips': ['Set cable at eye height', 'External rotate at end', 'Light weight — feel the stretch', 'Great for posture correction'],
            'youtube_id': 'HSoHeSjFCTg',
            'category': 'pull', 'emoji': '↩️',
        },
        {
            'name': 'Lat Pulldown',
            'muscles': ['Lats', 'Biceps', 'Rear Delts'],
            'difficulty': 'Beginner',
            'sets': '3–4', 'reps': '10–15',
            'equipment': 'Cable Machine',
            'description': 'Machine alternative to pull-ups. Great for building lat width and learning the pull-up movement pattern.',
            'tips': ['Pull to upper chest not behind neck', 'Lean back slightly', 'Arch your chest up to meet the bar', 'Control the return'],
            'youtube_id': 'CAwf7n6Luuc',
            'category': 'pull', 'emoji': '📥',
        },
    ],
    'legs': [
        {
            'name': 'Back Squat',
            'muscles': ['Quads', 'Glutes', 'Hamstrings', 'Core'],
            'difficulty': 'Intermediate',
            'sets': '3–5', 'reps': '5–10',
            'equipment': 'Barbell',
            'description': 'The king of lower body exercises. Bar on upper traps, squat until hip crease passes parallel.',
            'tips': ['Knees track over toes', 'Don\'t let heels rise', 'Chest up throughout', 'Drive through whole foot'],
            'youtube_id': 'ultKZYIQ-Sc',
            'category': 'legs', 'emoji': '🦵',
        },
        {
            'name': 'Romanian Deadlift',
            'muscles': ['Hamstrings', 'Glutes', 'Lower Back'],
            'difficulty': 'Intermediate',
            'sets': '3–4', 'reps': '8–12',
            'equipment': 'Barbell / Dumbbells',
            'description': 'Hip hinge movement targeting the hamstring-glute complex. Feel a deep stretch in hamstrings at the bottom.',
            'tips': ['Soft bend in knees', 'Push hips back — don\'t squat down', 'Bar stays close to legs', 'Feel the hamstring stretch'],
            'youtube_id': 'jEy_czb3RKA',
            'category': 'legs', 'emoji': '📍',
        },
        {
            'name': 'Walking Lunges',
            'muscles': ['Quads', 'Glutes', 'Hamstrings', 'Balance'],
            'difficulty': 'Beginner',
            'sets': '3', 'reps': '10–14 each',
            'equipment': 'Bodyweight / Dumbbells',
            'description': 'Dynamic single-leg exercise that builds strength, balance and coordination simultaneously.',
            'tips': ['Keep torso upright', 'Front knee over ankle', 'Touch rear knee lightly to floor', 'Step far enough forward'],
            'youtube_id': 'L8fvypPrKCA',
            'category': 'legs', 'emoji': '🚶',
        },
        {
            'name': 'Leg Press',
            'muscles': ['Quads', 'Glutes', 'Hamstrings'],
            'difficulty': 'Beginner',
            'sets': '3–4', 'reps': '10–20',
            'equipment': 'Machine',
            'description': 'A machine squat alternative for leg mass. Adjust foot position to target different muscles.',
            'tips': ['Don\'t lock out knees fully', 'Full depth ROM', 'High foot = more glutes', 'Low foot = more quads'],
            'youtube_id': 'IZxyjW7MPJQ',
            'category': 'legs', 'emoji': '🏋️',
        },
        {
            'name': 'Calf Raises',
            'muscles': ['Gastrocnemius', 'Soleus'],
            'difficulty': 'Beginner',
            'sets': '4–5', 'reps': '15–25',
            'equipment': 'Bodyweight / Machine',
            'description': 'Essential for complete lower leg development. Full stretch at bottom, full contraction at top.',
            'tips': ['Full range — go all the way down', 'Pause at the top', 'Try single-leg for more intensity', 'Slow tempo works best'],
            'youtube_id': 'gwLzBJYoWlI',
            'category': 'legs', 'emoji': '⬆️',
        },
        {
            'name': 'Glute Bridge',
            'muscles': ['Glutes', 'Hamstrings', 'Core'],
            'difficulty': 'Beginner',
            'sets': '3–4', 'reps': '12–20',
            'equipment': 'Bodyweight / Barbell',
            'description': 'Targets glutes through hip extension. Squeeze hard at top and hold for a moment.',
            'tips': ['Drive through heels', 'Squeeze glutes at top', 'Don\'t hyperextend lower back', 'Add barbell across hips for more load'],
            'youtube_id': 'OUgsJ8-Vi0E',
            'category': 'legs', 'emoji': '🌉',
        },
    ],
    'cardio': [
        {
            'name': 'HIIT Intervals',
            'muscles': ['Full Body', 'Cardiovascular System'],
            'difficulty': 'Advanced',
            'sets': '8–10', 'reps': '20s on / 10s off',
            'equipment': 'Bodyweight / Bike',
            'description': 'High-intensity interval training that maximizes calorie burn and cardio fitness in minimal time.',
            'tips': ['Go all-out during work periods', 'Rest is active recovery', 'Keep rest intervals short', 'Track heart rate for best results'],
            'youtube_id': 'ml6cT4AZdqI',
            'category': 'cardio', 'emoji': '🔥',
        },
        {
            'name': 'Jump Rope',
            'muscles': ['Calves', 'Shoulders', 'Cardio'],
            'difficulty': 'Beginner',
            'sets': '3–5', 'reps': '60–120 seconds',
            'equipment': 'Jump Rope',
            'description': 'Excellent full-body cardio. Burns more calories than jogging at the same perceived effort.',
            'tips': ['Land on balls of feet', 'Keep jumps small and efficient', 'Use wrists not arms to spin', 'Start with basic bounce, then progress'],
            'youtube_id': 'FJmRQ5iTXKE',
            'category': 'cardio', 'emoji': '🪢',
        },
        {
            'name': 'Burpees',
            'muscles': ['Full Body', 'Cardio'],
            'difficulty': 'Intermediate',
            'sets': '3–5', 'reps': '10–15',
            'equipment': 'Bodyweight',
            'description': 'A full-body conditioning exercise combining a squat, push-up, and jump. Maximum bang for your buck.',
            'tips': ['Keep core tight in push-up position', 'Jump as high as possible', 'Maintain form when fatigued', 'Scale by removing jump or push-up'],
            'youtube_id': 'dZgVxmf6jkA',
            'category': 'cardio', 'emoji': '💥',
        },
        {
            'name': 'Mountain Climbers',
            'muscles': ['Core', 'Hip Flexors', 'Cardio'],
            'difficulty': 'Beginner',
            'sets': '3–4', 'reps': '30–60 seconds',
            'equipment': 'Bodyweight',
            'description': 'A core-intense cardio exercise performed in push-up position. Drive knees alternately to chest at pace.',
            'tips': ['Keep hips level — don\'t pike up', 'Shoulders over wrists', 'Drive from core, not hip flexors', 'Control breathing throughout'],
            'youtube_id': 'nmwgirgXLYM',
            'category': 'cardio', 'emoji': '⛰️',
        },
        {
            'name': 'Box Jumps',
            'muscles': ['Quads', 'Glutes', 'Calves', 'Power'],
            'difficulty': 'Intermediate',
            'sets': '3–5', 'reps': '5–8',
            'equipment': 'Plyo Box',
            'description': 'Explosive plyometric exercise that builds power and athleticism. Land softly to protect your joints.',
            'tips': ['Land with soft knees', 'Step down — don\'t jump down', 'Start with a lower box', 'Full hip extension at top'],
            'youtube_id': 'NBY9-kTuHEk',
            'category': 'cardio', 'emoji': '📦',
        },
    ],
    'core': [
        {
            'name': 'Plank',
            'muscles': ['Core', 'Shoulders', 'Glutes'],
            'difficulty': 'Beginner',
            'sets': '3–4', 'reps': '30–90 seconds',
            'equipment': 'Bodyweight',
            'description': 'The foundational core stability exercise. Maintain a rigid body from head to heels.',
            'tips': ['Don\'t let hips sag or pike', 'Squeeze glutes and abs simultaneously', 'Breathe steadily', 'Progress by adding time or instability'],
            'youtube_id': 'pSHjTRCQxIw',
            'category': 'core', 'emoji': '🧱',
        },
        {
            'name': 'Hanging Leg Raises',
            'muscles': ['Lower Abs', 'Hip Flexors', 'Grip'],
            'difficulty': 'Intermediate',
            'sets': '3–4', 'reps': '10–15',
            'equipment': 'Pull-up Bar',
            'description': 'One of the best lower ab exercises. Hang from a bar and raise legs to parallel or higher.',
            'tips': ['Avoid swinging', 'Tuck pelvis under at top', 'Control descent', 'Bent-knee version is easier'],
            'youtube_id': 'hdng3Nm1x_E',
            'category': 'core', 'emoji': '⬆️',
        },
        {
            'name': 'Cable Crunches',
            'muscles': ['Rectus Abdominis', 'Obliques'],
            'difficulty': 'Beginner',
            'sets': '3–4', 'reps': '12–20',
            'equipment': 'Cable Machine',
            'description': 'Adds resistance to ab training. Kneel below cable pulley and crunch elbows toward knees.',
            'tips': ['Round your back for full contraction', 'Hips don\'t move — only spine flexes', 'Squeeze abs at bottom', 'Use moderate weight for control'],
            'youtube_id': 'AV5PZspDKoA',
            'category': 'core', 'emoji': '🔩',
        },
        {
            'name': 'Russian Twists',
            'muscles': ['Obliques', 'Transverse Abdominis'],
            'difficulty': 'Beginner',
            'sets': '3–4', 'reps': '20–30 total',
            'equipment': 'Bodyweight / Plate / Dumbbell',
            'description': 'Rotational core exercise targeting the obliques. Lean back 45° and rotate through full range.',
            'tips': ['Keep feet off ground for more challenge', 'Rotate from torso not arms', 'Touch floor with weight each side', 'Add weight as you progress'],
            'youtube_id': 'wkD8rjkodUI',
            'category': 'core', 'emoji': '🌀',
        },
        {
            'name': 'Ab Wheel Rollout',
            'muscles': ['Full Core', 'Lats', 'Shoulders'],
            'difficulty': 'Advanced',
            'sets': '3', 'reps': '8–12',
            'equipment': 'Ab Wheel',
            'description': 'One of the most effective core exercises. Roll out from knees while maintaining a rigid core.',
            'tips': ['Start from knees', 'Breathe out on the way out', 'Don\'t let lower back arch', 'Pause before rolling back'],
            'youtube_id': 'P7KqCpGWHsE',
            'category': 'core', 'emoji': '⭕',
        },
    ],
}


@login_required
def exercise_library(request):
    category = request.GET.get('category', 'all')
    search = request.GET.get('q', '').strip().lower()
    difficulty = request.GET.get('difficulty', 'all')

    # Flatten exercise database
    all_exercises = []
    for cat, exercises in EXERCISE_DATABASE.items():
        for ex in exercises:
            all_exercises.append(ex)

    # Filter by category
    if category != 'all':
        filtered = [e for e in all_exercises if e['category'] == category]
    else:
        filtered = all_exercises

    # Filter by difficulty
    if difficulty != 'all':
        filtered = [e for e in filtered if e['difficulty'].lower() == difficulty.lower()]

    # Filter by search
    if search:
        filtered = [
            e for e in filtered
            if search in e['name'].lower()
            or search in e['description'].lower()
            or any(search in m.lower() for m in e['muscles'])
            or search in e['equipment'].lower()
        ]

    # Get user's plan exercises for "In Your Plan" badges
    plan_exercise_names = set()
    active_plan = request.user.plans.filter(status='active').first()
    if active_plan:
        plan_exercise_names = set(
            Exercise.objects.filter(
                daily_workout__weekly_schedule__plan=active_plan
            ).values_list('name', flat=True)
        )

    categories = [
        ('all', 'All Exercises', '🏋️', len(all_exercises)),
        ('push', 'Push', '💪', len(EXERCISE_DATABASE['push'])),
        ('pull', 'Pull', '🔙', len(EXERCISE_DATABASE['pull'])),
        ('legs', 'Legs', '🦵', len(EXERCISE_DATABASE['legs'])),
        ('core', 'Core', '🧱', len(EXERCISE_DATABASE['core'])),
        ('cardio', 'Cardio', '🔥', len(EXERCISE_DATABASE['cardio'])),
    ]

    context = {
        'exercises': filtered,
        'category': category,
        'search': search,
        'difficulty': difficulty,
        'categories': categories,
        'plan_exercise_names': plan_exercise_names,
        'total_count': len(all_exercises),
        'filtered_count': len(filtered),
    }
    return render(request, 'dashboard/exercise_library.html', context)


# ─── Camera Features ──────────────────────────────────────────────────────────

@login_required
def progress_photos(request):
    """View and upload body transformation progress photos."""
    photos = ProgressPhoto.objects.filter(user=request.user).order_by('-date')

    if request.method == 'POST':
        image_data = request.POST.get('image_data')  # base64 from camera
        upload_file = request.FILES.get('photo_file')  # file upload
        date_str = request.POST.get('date') or str(datetime.date.today())
        pose = request.POST.get('pose', 'front')
        weight_at = request.POST.get('weight_at_time') or None
        body_fat_at = request.POST.get('body_fat_at_time') or None
        caption = request.POST.get('caption', '')
        notes = request.POST.get('notes', '')

        import base64
        from django.core.files.base import ContentFile

        photo = ProgressPhoto(
            user=request.user,
            date=date_str,
            pose=pose,
            weight_at_time=float(weight_at) if weight_at else None,
            body_fat_at_time=float(body_fat_at) if body_fat_at else None,
            caption=caption,
            notes=notes,
        )

        if image_data and image_data.startswith('data:image'):
            # Base64 from camera capture
            format_part, imgstr = image_data.split(';base64,')
            ext = format_part.split('/')[-1]
            filename = f"progress_{request.user.id}_{datetime.date.today()}_{pose}.{ext}"
            photo.image.save(filename, ContentFile(base64.b64decode(imgstr)), save=False)
            photo.save()
            messages.success(request, 'Progress photo saved!')
        elif upload_file:
            photo.image = upload_file
            photo.save()
            messages.success(request, 'Progress photo uploaded!')
        else:
            messages.error(request, 'No photo provided.')
            return redirect('progress_photos')

        return redirect('progress_photos')

    # Group photos by month for timeline view
    from itertools import groupby
    from django.db.models.functions import TruncMonth
    monthly_groups = {}
    for photo in photos:
        key = photo.date.strftime('%B %Y')
        monthly_groups.setdefault(key, []).append(photo)

    # Stats
    first_photo = photos.last()
    latest_photo = photos.first()
    total_photos = photos.count()

    pose_choices = ProgressPhoto.POSE_CHOICES

    context = {
        'photos': photos,
        'monthly_groups': monthly_groups,
        'first_photo': first_photo,
        'latest_photo': latest_photo,
        'total_photos': total_photos,
        'pose_choices': pose_choices,
        'today': datetime.date.today(),
    }
    return render(request, 'dashboard/progress_photos.html', context)


@login_required
def delete_progress_photo(request, photo_id):
    photo = get_object_or_404(ProgressPhoto, id=photo_id, user=request.user)
    if request.method == 'POST':
        # Delete the file too
        if photo.image:
            import os
            if os.path.isfile(photo.image.path):
                os.remove(photo.image.path)
        photo.delete()
        messages.success(request, 'Photo deleted.')
    return redirect('progress_photos')


@login_required
def form_checker(request):
    """AI pose detection form checker page — client side only (TensorFlow.js)."""
    active_plan = request.user.plans.filter(status='active').first()
    context = {'active_plan': active_plan}
    return render(request, 'dashboard/form_checker.html', context)


@login_required
def diet_plan(request):
    """Comprehensive veg / non-veg diet plan with nutritional breakdown."""
    from .diet_data import DIET_PLANS, DAILY_TARGETS, NUTRIENT_INFO

    diet_type = request.GET.get('type', 'veg')
    if diet_type not in DIET_PLANS:
        diet_type = 'veg'

    plan_data = DIET_PLANS[diet_type]

    # Compute daily macro totals from primary meals
    total_cal = sum(m['primary']['calories'] for m in plan_data['meals'])
    total_protein = sum(m['primary']['protein'] for m in plan_data['meals'])
    total_carbs = sum(m['primary']['carbs'] for m in plan_data['meals'])
    total_fat = sum(m['primary']['fat'] for m in plan_data['meals'])
    total_fiber = sum(m['primary']['fiber'] for m in plan_data['meals'])

    context = {
        'diet_type': diet_type,
        'plan': plan_data,
        'all_plans': DIET_PLANS,
        'daily_targets': DAILY_TARGETS,
        'nutrient_info': NUTRIENT_INFO,
        'totals': {
            'calories': total_cal,
            'protein': total_protein,
            'carbs': total_carbs,
            'fat': total_fat,
            'fiber': total_fiber,
        },
    }
    return render(request, 'dashboard/diet_plan.html', context)


@login_required
def diet_generator(request):
    """Dynamically generate a customized diet plan based on user-supplied ingredients."""
    from .diet_data import DIET_PLANS, DAILY_TARGETS, NUTRIENT_INFO, generate_diet_from_ingredients
    
    ingredients = ""
    diet_type = "veg"
    results = None
    totals = None

    if request.method == 'POST':
        ingredients = request.POST.get('ingredients', '').strip()
        diet_type = request.POST.get('type', 'veg')
        
        if not ingredients:
            messages.warning(request, "Please enter at least one ingredient.")
        else:
            try:
                results = generate_diet_from_ingredients(ingredients, diet_type)
                
                # Compute daily totals from primary matches / custom meals
                total_cal = sum(m['primary']['calories'] for m in results['meals'])
                total_protein = sum(m['primary']['protein'] for m in results['meals'])
                total_carbs = sum(m['primary']['carbs'] for m in results['meals'])
                total_fat = sum(m['primary']['fat'] for m in results['meals'])
                total_fiber = sum(m['primary']['fiber'] for m in results['meals'])
                
                totals = {
                    'calories': total_cal,
                    'protein': total_protein,
                    'carbs': total_carbs,
                    'fat': total_fat,
                    'fiber': total_fiber,
                }
                messages.success(request, "Custom diet plan generated successfully! ✨")
            except Exception as e:
                messages.error(request, f"Error generating plan: {str(e)}")

    context = {
        'ingredients': ingredients,
        'diet_type': diet_type,
        'results': results,
        'totals': totals,
        'daily_targets': DAILY_TARGETS,
        'nutrient_info': NUTRIENT_INFO,
    }
    return render(request, 'dashboard/diet_generator.html', context)
