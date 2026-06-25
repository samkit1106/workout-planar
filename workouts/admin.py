from django.contrib import admin
from .models import (
    UserProfile, WorkoutPreferences, WorkoutPlan, WeeklySchedule,
    DailyWorkout, Exercise, WorkoutSession, ActualExerciseEntry,
    SessionScore, WeeklyPerformanceReport, Improvement
)

@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'current_weight', 'height', 'body_fat_percent', 'target_weight', 'updated_at']
    search_fields = ['user__username', 'user__email']
    list_filter = ['created_at']

@admin.register(WorkoutPreferences)
class WorkoutPreferencesAdmin(admin.ModelAdmin):
    list_display = ['user', 'training_goal', 'experience_level', 'days_per_week', 'plan_duration_weeks']
    list_filter = ['training_goal', 'experience_level']
    search_fields = ['user__username']

@admin.register(WorkoutPlan)
class WorkoutPlanAdmin(admin.ModelAdmin):
    list_display = ['title', 'user', 'status', 'start_date', 'end_date', 'version', 'current_week_number']
    list_filter = ['status', 'created_at']
    search_fields = ['title', 'user__username']

@admin.register(WeeklySchedule)
class WeeklyScheduleAdmin(admin.ModelAdmin):
    list_display = ['plan', 'week_number', 'created_at']
    list_filter = ['week_number']

@admin.register(DailyWorkout)
class DailyWorkoutAdmin(admin.ModelAdmin):
    list_display = ['day_name', 'focus', 'date', 'estimated_duration_minutes', 'weekly_schedule']
    list_filter = ['day_name', 'focus']
    search_fields = ['focus', 'notes']

@admin.register(Exercise)
class ExerciseAdmin(admin.ModelAdmin):
    list_display = ['name', 'type', 'sets', 'reps', 'weight', 'daily_workout']
    list_filter = ['type']
    search_fields = ['name']

@admin.register(WorkoutSession)
class WorkoutSessionAdmin(admin.ModelAdmin):
    list_display = ['user', 'date', 'status', 'total_score', 'submitted_at']
    list_filter = ['status', 'date']
    search_fields = ['user__username']

@admin.register(ActualExerciseEntry)
class ActualExerciseEntryAdmin(admin.ModelAdmin):
    list_display = ['exercise_name', 'type', 'sets_completed', 'reps_completed', 'weight_used', 'was_skipped']
    list_filter = ['type', 'was_skipped']
    search_fields = ['exercise_name']

@admin.register(SessionScore)
class SessionScoreAdmin(admin.ModelAdmin):
    list_display = ['session', 'final_score', 'completion_score', 'volume_score', 'intensity_score', 'consistency_score']
    list_filter = ['created_at']

@admin.register(WeeklyPerformanceReport)
class WeeklyPerformanceReportAdmin(admin.ModelAdmin):
    list_display = ['user', 'plan', 'week_number', 'average_score', 'adherence_percent', 'generated_at']
    list_filter = ['week_number', 'generated_at']

@admin.register(Improvement)
class ImprovementAdmin(admin.ModelAdmin):
    list_display = ['plan', 'week_number', 'target_name', 'change_type', 'priority', 'applied']
    list_filter = ['change_type', 'applied', 'target_type']
    search_fields = ['target_name', 'reason']
