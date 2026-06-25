import datetime
import random
from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from workouts.models import (
    UserProfile, WorkoutPreferences, WorkoutPlan, WeeklySchedule,
    DailyWorkout, Exercise, WorkoutSession, ActualExerciseEntry,
    SessionScore, WeeklyPerformanceReport, Improvement
)
from workouts.scoring import calculate_session_score, generate_weekly_report


class Command(BaseCommand):
    help = 'Seeds the database with demo data for the Workout Planner app'

    def handle(self, *args, **options):
        self.stdout.write('[seed_data] Seeding database...')

        #  Create or fetch demo user 
        user, created = User.objects.get_or_create(
            username='demo',
            defaults={
                'email': 'demo@workout.com',
                'first_name': 'Alex',
                'last_name': 'Demo',
            }
        )
        if created:
            user.set_password('demo1234')
            user.save()
            self.stdout.write('   Created demo user (username: demo, password: demo1234)')
        else:
            self.stdout.write('    Demo user already exists  skipping creation')

        # Clean up old data for clean re-seed
        UserProfile.objects.filter(user=user).delete()
        WorkoutPreferences.objects.filter(user=user).delete()
        WorkoutPlan.objects.filter(user=user).delete()

        #  Profile 
        profile = UserProfile.objects.create(
            user=user,
            current_weight=80.0,
            height=178.0,
            body_fat_percent=18.5,
            target_weight=75.0,
            target_body_fat_percent=14.0,
        )
        self.stdout.write('   Created UserProfile')

        #  Preferences 
        prefs = WorkoutPreferences.objects.create(
            user=user,
            days_per_week=4,
            hours_per_day=1.0,
            include_cardio=True,
            available_equipment=['barbell', 'dumbbell', 'pull_up_bar', 'cable_machine'],
            plan_duration_weeks=4,
            training_goal='muscle_gain',
            experience_level='intermediate',
        )
        self.stdout.write('   Created WorkoutPreferences')

        #  Workout Plan 
        today = datetime.date.today()
        start = today - datetime.timedelta(weeks=2)  # started 2 weeks ago
        plan = WorkoutPlan.objects.create(
            user=user,
            title='Muscle Gain Plan  Intermediate',
            status='active',
            start_date=start,
            end_date=start + datetime.timedelta(weeks=4),
            current_week_number=3,
            version=1,
        )
        self.stdout.write('   Created WorkoutPlan')

        focus_rotation = ['push', 'pull', 'legs', 'push', 'rest', 'rest', 'rest']
        day_names = ['monday', 'tuesday', 'wednesday', 'thursday', 'friday', 'saturday', 'sunday']

        EXERCISES = {
            'push': [
                {'name': 'Bench Press', 'type': 'strength', 'sets': 4, 'reps': 8, 'weight': 70.0, 'rest_seconds': 90, 'equipment': ['barbell'], 'target_muscle_groups': ['chest', 'triceps']},
                {'name': 'Overhead Press', 'type': 'strength', 'sets': 3, 'reps': 10, 'weight': 45.0, 'rest_seconds': 90, 'equipment': ['barbell'], 'target_muscle_groups': ['shoulders', 'triceps']},
                {'name': 'Incline Dumbbell Press', 'type': 'strength', 'sets': 3, 'reps': 10, 'weight': 22.0, 'rest_seconds': 60, 'equipment': ['dumbbell'], 'target_muscle_groups': ['chest']},
                {'name': 'Tricep Dips', 'type': 'strength', 'sets': 3, 'reps': 12, 'weight': None, 'rest_seconds': 60, 'equipment': [], 'target_muscle_groups': ['triceps']},
                {'name': 'Lateral Raises', 'type': 'strength', 'sets': 3, 'reps': 15, 'weight': 10.0, 'rest_seconds': 45, 'equipment': ['dumbbell'], 'target_muscle_groups': ['shoulders']},
            ],
            'pull': [
                {'name': 'Deadlift', 'type': 'strength', 'sets': 4, 'reps': 5, 'weight': 90.0, 'rest_seconds': 120, 'equipment': ['barbell'], 'target_muscle_groups': ['back', 'hamstrings']},
                {'name': 'Barbell Rows', 'type': 'strength', 'sets': 4, 'reps': 8, 'weight': 55.0, 'rest_seconds': 90, 'equipment': ['barbell'], 'target_muscle_groups': ['back', 'biceps']},
                {'name': 'Pull-ups', 'type': 'strength', 'sets': 3, 'reps': 8, 'weight': None, 'rest_seconds': 90, 'equipment': ['pull_up_bar'], 'target_muscle_groups': ['back', 'biceps']},
                {'name': 'Dumbbell Curls', 'type': 'strength', 'sets': 3, 'reps': 12, 'weight': 14.0, 'rest_seconds': 60, 'equipment': ['dumbbell'], 'target_muscle_groups': ['biceps']},
            ],
            'legs': [
                {'name': 'Back Squat', 'type': 'strength', 'sets': 4, 'reps': 8, 'weight': 80.0, 'rest_seconds': 120, 'equipment': ['barbell'], 'target_muscle_groups': ['quads', 'glutes']},
                {'name': 'Romanian Deadlift', 'type': 'strength', 'sets': 3, 'reps': 10, 'weight': 65.0, 'rest_seconds': 90, 'equipment': ['barbell'], 'target_muscle_groups': ['hamstrings', 'glutes']},
                {'name': 'Walking Lunges', 'type': 'strength', 'sets': 3, 'reps': 12, 'weight': 18.0, 'rest_seconds': 60, 'equipment': ['dumbbell'], 'target_muscle_groups': ['quads', 'glutes']},
                {'name': 'Calf Raises', 'type': 'strength', 'sets': 4, 'reps': 20, 'weight': None, 'rest_seconds': 45, 'equipment': [], 'target_muscle_groups': ['calves']},
            ],
        }

        all_workouts = []  # track for session creation

        for week_num in range(1, 5):
            schedule = WeeklySchedule.objects.create(plan=plan, week_number=week_num)
            week_start = start + datetime.timedelta(weeks=week_num - 1)
            week_workouts = []

            for day_idx in range(7):
                focus = focus_rotation[day_idx]
                if focus == 'rest':
                    continue

                date = week_start + datetime.timedelta(days=day_idx)
                daily = DailyWorkout.objects.create(
                    weekly_schedule=schedule,
                    date=date,
                    day_name=day_names[day_idx],
                    focus=focus.capitalize(),
                    estimated_duration_minutes=60,
                    notes=f'Week {week_num}  {focus.capitalize()} day',
                )

                for order, ex_data in enumerate(EXERCISES[focus]):
                    Exercise.objects.create(
                        daily_workout=daily,
                        name=ex_data['name'],
                        type=ex_data['type'],
                        sets=ex_data['sets'],
                        reps=ex_data['reps'],
                        weight=ex_data['weight'],
                        rest_seconds=ex_data['rest_seconds'],
                        order_index=order,
                        equipment=ex_data['equipment'],
                        target_muscle_groups=ex_data['target_muscle_groups'],
                    )
                week_workouts.append(daily)
            all_workouts.append((week_num, week_workouts))

        self.stdout.write('   Created 4-week plan with workouts and exercises')

        #  Sessions for Week 1 & 2 (simulate completed) 
        for week_num, workouts in all_workouts[:2]:
            for daily in workouts:
                if daily.date >= today:
                    continue  # don't log future dates
                status = random.choices(['completed', 'completed', 'partial'], weights=[7, 7, 3])[0]
                session = WorkoutSession.objects.create(
                    user=user,
                    plan=plan,
                    scheduled_workout=daily,
                    date=daily.date,
                    status=status,
                )
                for exercise in daily.exercises.all():
                    was_skipped = (status == 'skipped') or (status == 'partial' and random.random() < 0.2)
                    entry = ActualExerciseEntry(
                        session=session,
                        exercise_name=exercise.name,
                        type=exercise.type,
                        was_skipped=was_skipped,
                    )
                    if not was_skipped:
                        variance = random.uniform(0.85, 1.1)
                        entry.sets_completed = exercise.sets
                        entry.reps_completed = max(1, int((exercise.reps or 8) * variance))
                        entry.weight_used = round(float(exercise.weight or 0) * variance, 1) if exercise.weight else None
                        entry.intensity = min(10, max(5, int(7 * variance)))
                    entry.save()

                calculate_session_score(session)
                self.stdout.write(f'     Logged session: {daily.day_name} wk{week_num}  score: {session.total_score:.1f}')

        #  Weekly Reports for weeks 1 & 2 
        for week_num in [1, 2]:
            report = generate_weekly_report(user, plan, week_num)
            self.stdout.write(f'   Generated weekly report for week {week_num}: adherence={report.adherence_percent:.0f}%')

        self.stdout.write('')
        self.stdout.write(self.style.SUCCESS(' Database seeded successfully!'))
        self.stdout.write('  Login: username=demo, password=demo1234')

