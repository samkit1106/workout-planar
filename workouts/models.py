from django.db import models
from django.contrib.auth.models import User
import uuid


class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    current_weight = models.FloatField(help_text='Weight in kg')
    height = models.FloatField(help_text='Height in cm')
    body_fat_percent = models.FloatField(null=True, blank=True)
    target_weight = models.FloatField(null=True, blank=True)
    target_body_fat_percent = models.FloatField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.user.username}'s Profile — {self.current_weight}kg / {self.height}cm"


class WorkoutPreferences(models.Model):
    GOAL_CHOICES = [
        ('fat_loss', 'Fat Loss'),
        ('muscle_gain', 'Muscle Gain'),
        ('strength', 'Strength'),
        ('endurance', 'Endurance'),
        ('general_fitness', 'General Fitness'),
        ('abs', 'Targeted: Abs'),
        ('chest', 'Targeted: Chest'),
        ('back', 'Targeted: Back'),
        ('arms', 'Targeted: Arms'),
        ('shoulders', 'Targeted: Shoulders'),
        ('legs_focus', 'Targeted: Legs'),
    ]
    EXPERIENCE_CHOICES = [
        ('beginner', 'Beginner'),
        ('intermediate', 'Intermediate'),
        ('advanced', 'Advanced'),
    ]
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='preferences')
    days_per_week = models.IntegerField(default=3)
    hours_per_day = models.FloatField(default=1.0)
    include_cardio = models.BooleanField(default=True)
    available_equipment = models.JSONField(default=list, blank=True)  # list of strings
    plan_duration_weeks = models.IntegerField(default=4)
    training_goal = models.CharField(max_length=20, choices=GOAL_CHOICES, default='general_fitness')
    experience_level = models.CharField(max_length=20, choices=EXPERIENCE_CHOICES, default='beginner')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name_plural = 'Workout preferences'

    def __str__(self):
        return f"{self.user.username}'s Preferences — {self.get_training_goal_display()} / {self.days_per_week}d"


class WorkoutPlan(models.Model):
    STATUS_CHOICES = [
        ('active', 'Active'),
        ('paused', 'Paused'),
        ('completed', 'Completed'),
        ('archived', 'Archived'),
    ]
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='plans')
    title = models.CharField(max_length=200)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='active')
    start_date = models.DateField()
    end_date = models.DateField()
    current_week_number = models.IntegerField(default=1)
    version = models.IntegerField(default=1)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.title} ({self.get_status_display()}) — {self.user.username}"


class WeeklySchedule(models.Model):
    plan = models.ForeignKey(WorkoutPlan, on_delete=models.CASCADE, related_name='weeks')
    week_number = models.IntegerField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ['plan', 'week_number']
        ordering = ['week_number']

    def __str__(self):
        return f"{self.plan.title} — Week {self.week_number}"


class DailyWorkout(models.Model):
    DAY_CHOICES = [
        ('monday', 'Monday'), ('tuesday', 'Tuesday'), ('wednesday', 'Wednesday'),
        ('thursday', 'Thursday'), ('friday', 'Friday'), ('saturday', 'Saturday'), ('sunday', 'Sunday'),
    ]
    weekly_schedule = models.ForeignKey(WeeklySchedule, on_delete=models.CASCADE, related_name='daily_workouts')
    date = models.DateField()
    day_name = models.CharField(max_length=10, choices=DAY_CHOICES)
    focus = models.CharField(max_length=50)  # push, pull, legs, full body, cardio
    estimated_duration_minutes = models.IntegerField(default=60)
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['date']

    def __str__(self):
        return f"{self.get_day_name_display()} — {self.focus} ({self.date})"


class Exercise(models.Model):
    TYPE_CHOICES = [
        ('strength', 'Strength'), ('cardio', 'Cardio'),
        ('mobility', 'Mobility'), ('core', 'Core'),
    ]
    daily_workout = models.ForeignKey(DailyWorkout, on_delete=models.CASCADE, related_name='exercises')
    name = models.CharField(max_length=100)
    type = models.CharField(max_length=20, choices=TYPE_CHOICES, default='strength')
    sets = models.IntegerField(null=True, blank=True)
    reps = models.IntegerField(null=True, blank=True)
    weight = models.FloatField(null=True, blank=True)
    duration_minutes = models.FloatField(null=True, blank=True)
    intensity = models.IntegerField(null=True, blank=True)  # 1-10
    rest_seconds = models.IntegerField(null=True, blank=True)
    order_index = models.IntegerField(default=0)
    equipment = models.JSONField(default=list, blank=True)
    target_muscle_groups = models.JSONField(default=list, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['order_index']

    def __str__(self):
        parts = [self.name]
        if self.sets and self.reps:
            parts.append(f"{self.sets}x{self.reps}")
        if self.weight:
            parts.append(f"@ {self.weight}kg")
        if self.duration_minutes:
            parts.append(f"{self.duration_minutes}min")
        return ' — '.join(parts)


class WorkoutSession(models.Model):
    STATUS_CHOICES = [
        ('completed', 'Completed'), ('partial', 'Partial'), ('skipped', 'Skipped'),
    ]
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='sessions')
    plan = models.ForeignKey(WorkoutPlan, on_delete=models.CASCADE, related_name='sessions')
    scheduled_workout = models.ForeignKey(DailyWorkout, on_delete=models.CASCADE, related_name='sessions')
    date = models.DateField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='completed')
    total_score = models.FloatField(null=True, blank=True)
    submitted_at = models.DateTimeField(auto_now_add=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        score_str = f" — Score: {self.total_score:.0f}" if self.total_score else ""
        return f"Session {self.date} ({self.get_status_display()}){score_str}"


class ActualExerciseEntry(models.Model):
    TYPE_CHOICES = Exercise.TYPE_CHOICES
    session = models.ForeignKey(WorkoutSession, on_delete=models.CASCADE, related_name='entries')
    exercise_name = models.CharField(max_length=100)
    type = models.CharField(max_length=20, choices=TYPE_CHOICES, default='strength')
    sets_completed = models.IntegerField(null=True, blank=True)
    reps_completed = models.IntegerField(null=True, blank=True)
    weight_used = models.FloatField(null=True, blank=True)
    duration_minutes = models.FloatField(null=True, blank=True)
    intensity = models.IntegerField(null=True, blank=True)
    notes = models.TextField(blank=True)
    was_skipped = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name_plural = 'Actual exercise entries'

    def __str__(self):
        if self.was_skipped:
            return f"{self.exercise_name} — SKIPPED"
        parts = [self.exercise_name]
        if self.sets_completed and self.reps_completed:
            parts.append(f"{self.sets_completed}x{self.reps_completed}")
        if self.weight_used:
            parts.append(f"@ {self.weight_used}kg")
        return ' — '.join(parts)


class SessionScore(models.Model):
    session = models.OneToOneField(WorkoutSession, on_delete=models.CASCADE, related_name='score')
    completion_score = models.FloatField(default=0)
    volume_score = models.FloatField(default=0)
    intensity_score = models.FloatField(default=0)
    consistency_score = models.FloatField(default=0)
    final_score = models.FloatField(default=0)
    feedback_summary = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Score for {self.session} — {self.final_score:.1f}/100"


class WeeklyPerformanceReport(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='weekly_reports')
    plan = models.ForeignKey(WorkoutPlan, on_delete=models.CASCADE, related_name='weekly_reports')
    week_number = models.IntegerField()
    planned_workouts = models.IntegerField(default=0)
    completed_workouts = models.IntegerField(default=0)
    skipped_workouts = models.IntegerField(default=0)
    average_score = models.FloatField(default=0)
    total_volume_change_percent = models.FloatField(default=0)
    adherence_percent = models.FloatField(default=0)
    recovery_flags = models.JSONField(default=list, blank=True)
    ai_summary = models.TextField(blank=True)
    generated_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return (
            f"Week {self.week_number} Report — {self.user.username} — "
            f"Adherence {self.adherence_percent:.0f}%"
        )


class Improvement(models.Model):
    TARGET_TYPE_CHOICES = [
        ('exercise', 'Exercise'), ('day', 'Day'), ('week', 'Week'), ('plan', 'Plan'),
    ]
    CHANGE_TYPE_CHOICES = [
        ('increase_weight', 'Increase Weight'), ('decrease_weight', 'Decrease Weight'),
        ('increase_duration', 'Increase Duration'), ('reduce_volume', 'Reduce Volume'),
        ('swap_exercise', 'Swap Exercise'), ('add_rest', 'Add Rest'),
        ('change_intensity', 'Change Intensity'),
    ]
    plan = models.ForeignKey(WorkoutPlan, on_delete=models.CASCADE, related_name='improvements')
    week_number = models.IntegerField()
    date_to_apply = models.DateField()
    target_type = models.CharField(max_length=20, choices=TARGET_TYPE_CHOICES)
    target_name = models.CharField(max_length=100)
    change_type = models.CharField(max_length=30, choices=CHANGE_TYPE_CHOICES)
    old_value = models.CharField(max_length=100, blank=True)
    new_value = models.CharField(max_length=100, blank=True)
    reason = models.TextField()
    priority = models.IntegerField(default=50)  # 1-100
    applied = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-priority']

    def __str__(self):
        return (
            f"{self.get_change_type_display()} → {self.target_name} "
            f"(Week {self.week_number}, Priority {self.priority})"
        )


class ProgressPhoto(models.Model):
    """Stores body transformation progress photos taken via camera or uploaded."""
    POSE_CHOICES = [
        ('front', 'Front'),
        ('back', 'Back'),
        ('side_left', 'Side Left'),
        ('side_right', 'Side Right'),
        ('flex', 'Flex Shot'),
        ('full', 'Full Body'),
    ]
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='progress_photos')
    image = models.ImageField(upload_to='progress_photos/%Y/%m/', help_text='Photo file')
    date = models.DateField()
    pose = models.CharField(max_length=20, choices=POSE_CHOICES, default='front')
    weight_at_time = models.FloatField(null=True, blank=True, help_text='Weight in kg at time of photo')
    body_fat_at_time = models.FloatField(null=True, blank=True, help_text='Body fat % at time of photo')
    caption = models.CharField(max_length=200, blank=True)
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-date']

    def __str__(self):
        return f"{self.user.username} — {self.pose} — {self.date}"
