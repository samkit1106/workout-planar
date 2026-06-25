from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

from .models import (
    UserProfile,
    WorkoutPreferences,
    WorkoutSession,
    ActualExerciseEntry,
)


EQUIPMENT_CHOICES = [
    ('barbell', 'Barbell'),
    ('dumbbell', 'Dumbbell'),
    ('kettlebell', 'Kettlebell'),
    ('pull_up_bar', 'Pull-up Bar'),
    ('resistance_bands', 'Resistance Bands'),
    ('treadmill', 'Treadmill'),
    ('stationary_bike', 'Stationary Bike'),
    ('cable_machine', 'Cable Machine'),
    ('bodyweight_only', 'Bodyweight Only'),
]


class UserRegistrationForm(UserCreationForm):
    email = forms.EmailField(
        required=True,
        widget=forms.EmailInput(attrs={
            'class': 'form-control',
            'placeholder': 'Email address',
        }),
    )

    class Meta:
        model = User
        fields = ('username', 'email', 'password1', 'password2')
        widgets = {
            'username': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Choose a username',
            }),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['password1'].widget.attrs.update({
            'class': 'form-control',
            'placeholder': 'Password',
        })
        self.fields['password2'].widget.attrs.update({
            'class': 'form-control',
            'placeholder': 'Confirm password',
        })

    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data['email']
        if commit:
            user.save()
        return user


class UserProfileForm(forms.ModelForm):
    class Meta:
        model = UserProfile
        fields = [
            'current_weight',
            'height',
            'body_fat_percent',
            'target_weight',
            'target_body_fat_percent',
        ]
        widgets = {
            'current_weight': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'e.g. 75',
                'step': '0.1',
                'min': '30',
                'max': '300',
            }),
            'height': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'e.g. 175',
                'step': '0.1',
                'min': '100',
                'max': '250',
            }),
            'body_fat_percent': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'e.g. 18',
                'step': '0.1',
                'min': '3',
                'max': '60',
            }),
            'target_weight': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'e.g. 70',
                'step': '0.1',
                'min': '30',
                'max': '300',
            }),
            'target_body_fat_percent': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'e.g. 15',
                'step': '0.1',
                'min': '3',
                'max': '60',
            }),
        }
        labels = {
            'current_weight': 'Current Weight (kg)',
            'height': 'Height (cm)',
            'body_fat_percent': 'Body Fat %',
            'target_weight': 'Target Weight (kg)',
            'target_body_fat_percent': 'Target Body Fat %',
        }


class WorkoutPreferencesForm(forms.ModelForm):
    available_equipment = forms.MultipleChoiceField(
        choices=EQUIPMENT_CHOICES,
        widget=forms.CheckboxSelectMultiple(attrs={'class': 'form-check-input'}),
        required=False,
        help_text='Select all equipment you have access to.',
    )

    class Meta:
        model = WorkoutPreferences
        fields = [
            'days_per_week',
            'hours_per_day',
            'include_cardio',
            'available_equipment',
            'plan_duration_weeks',
            'training_goal',
            'experience_level',
        ]
        widgets = {
            'days_per_week': forms.NumberInput(attrs={
                'class': 'form-control',
                'min': '1',
                'max': '7',
            }),
            'hours_per_day': forms.NumberInput(attrs={
                'class': 'form-control',
                'step': '0.25',
                'min': '0.25',
                'max': '4',
            }),
            'include_cardio': forms.CheckboxInput(attrs={
                'class': 'form-check-input',
            }),
            'plan_duration_weeks': forms.NumberInput(attrs={
                'class': 'form-control',
                'min': '1',
                'max': '16',
            }),
            'training_goal': forms.Select(attrs={
                'class': 'form-select',
            }),
            'experience_level': forms.Select(attrs={
                'class': 'form-select',
            }),
        }
        labels = {
            'days_per_week': 'Workout Days per Week',
            'hours_per_day': 'Hours per Session',
            'include_cardio': 'Include Cardio',
            'plan_duration_weeks': 'Plan Duration (weeks)',
            'training_goal': 'Primary Training Goal',
            'experience_level': 'Experience Level',
        }


class WorkoutLogForm(forms.Form):
    STATUS_CHOICES = [
        ('completed', 'Completed'),
        ('partial', 'Partial'),
        ('skipped', 'Skipped'),
    ]
    status = forms.ChoiceField(
        choices=STATUS_CHOICES,
        widget=forms.Select(attrs={'class': 'form-select'}),
        initial='completed',
    )


class ActualExerciseEntryForm(forms.Form):
    exercise_name = forms.CharField(
        widget=forms.HiddenInput(),
    )
    exercise_type = forms.CharField(
        widget=forms.HiddenInput(),
    )
    sets_completed = forms.IntegerField(
        required=False,
        widget=forms.NumberInput(attrs={
            'class': 'form-control form-control-sm',
            'min': '0',
            'max': '20',
            'placeholder': 'Sets',
        }),
    )
    reps_completed = forms.IntegerField(
        required=False,
        widget=forms.NumberInput(attrs={
            'class': 'form-control form-control-sm',
            'min': '0',
            'max': '100',
            'placeholder': 'Reps',
        }),
    )
    weight_used = forms.FloatField(
        required=False,
        widget=forms.NumberInput(attrs={
            'class': 'form-control form-control-sm',
            'step': '0.5',
            'min': '0',
            'placeholder': 'kg',
        }),
    )
    duration_minutes = forms.FloatField(
        required=False,
        widget=forms.NumberInput(attrs={
            'class': 'form-control form-control-sm',
            'step': '0.5',
            'min': '0',
            'placeholder': 'min',
        }),
    )
    intensity = forms.IntegerField(
        required=False,
        widget=forms.NumberInput(attrs={
            'class': 'form-control form-control-sm',
            'min': '1',
            'max': '10',
            'placeholder': '1-10',
        }),
    )
    notes = forms.CharField(
        required=False,
        widget=forms.TextInput(attrs={
            'class': 'form-control form-control-sm',
            'placeholder': 'Notes…',
        }),
    )
    was_skipped = forms.BooleanField(
        required=False,
        widget=forms.CheckboxInput(attrs={
            'class': 'form-check-input',
        }),
    )
