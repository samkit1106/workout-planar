"""
Workout Planner & Scorer — Scoring Engine

Provides three public functions:
  • calculate_exercise_score(planned, actual) → dict with component scores
  • calculate_session_score(session)          → creates/updates SessionScore
  • generate_weekly_report(user, plan, week)  → creates WeeklyPerformanceReport + Improvements
"""

from django.utils import timezone

from .models import (
    ActualExerciseEntry,
    DailyWorkout,
    Exercise,
    Improvement,
    SessionScore,
    WeeklyPerformanceReport,
    WeeklySchedule,
    WorkoutSession,
)


# ---------------------------------------------------------------------------
#  Per-exercise scoring
# ---------------------------------------------------------------------------

def calculate_exercise_score(planned_exercise, actual_entry):
    """
    Compare a single planned Exercise against its ActualExerciseEntry.

    Returns a dict:
        {
            'completion_score': float 0-100,
            'volume_score':     float 0-120,
            'intensity_score':  float 0-120,
            'weighted_score':   float 0-100 (final),
        }
    """
    # Skipped → flat zero
    if actual_entry is None or actual_entry.was_skipped:
        return {
            'completion_score': 0.0,
            'volume_score': 0.0,
            'intensity_score': 0.0,
            'weighted_score': 0.0,
        }

    # --- Completion score (binary: did they log it?) -----------------------
    completion_score = 100.0

    # --- Volume score (sets × reps ratio, capped at 120) -------------------
    planned_volume = (planned_exercise.sets or 0) * (planned_exercise.reps or 0)
    actual_volume = (actual_entry.sets_completed or 0) * (actual_entry.reps_completed or 0)

    if planned_exercise.type in ('cardio', 'mobility'):
        # For cardio / mobility, volume is measured by duration
        planned_volume = planned_exercise.duration_minutes or 0
        actual_volume = actual_entry.duration_minutes or 0

    if planned_volume > 0:
        volume_score = min((actual_volume / planned_volume) * 100, 120.0)
    else:
        # No planned volume data — give full marks if they logged anything
        volume_score = 100.0 if actual_volume > 0 else 0.0

    # --- Intensity score (weight or RPE ratio, capped at 120) --------------
    planned_weight = planned_exercise.weight or 0
    actual_weight = actual_entry.weight_used or 0
    planned_intensity = planned_exercise.intensity or 0
    actual_intensity = actual_entry.intensity or 0

    if planned_weight > 0:
        intensity_score = min((actual_weight / planned_weight) * 100, 120.0)
    elif planned_intensity > 0:
        intensity_score = min((actual_intensity / planned_intensity) * 100, 120.0)
    else:
        intensity_score = 100.0  # no intensity target → full marks

    # --- Weighted average (completion 40%, volume 35%, intensity 25%) ------
    weighted_score = (
        completion_score * 0.40
        + volume_score * 0.35
        + intensity_score * 0.25
    )
    # Clamp to 0-100 for the final number
    weighted_score = max(0.0, min(weighted_score, 100.0))

    return {
        'completion_score': round(completion_score, 2),
        'volume_score': round(volume_score, 2),
        'intensity_score': round(intensity_score, 2),
        'weighted_score': round(weighted_score, 2),
    }


# ---------------------------------------------------------------------------
#  Per-session scoring
# ---------------------------------------------------------------------------

def calculate_session_score(session):
    """
    Score a complete WorkoutSession.

    1. Match each planned exercise to its actual entry (by name).
    2. Compute per-exercise scores.
    3. Aggregate into completion / volume / intensity / consistency components.
    4. Persist a SessionScore and update session.total_score.

    Returns the created/updated SessionScore instance.
    """
    planned_exercises = list(
        session.scheduled_workout.exercises.all().order_by('order_index')
    )
    actual_entries = {
        entry.exercise_name.lower(): entry
        for entry in session.entries.all()
    }

    if not planned_exercises:
        # Nothing planned — give a baseline score
        score_obj, _ = SessionScore.objects.update_or_create(
            session=session,
            defaults={
                'completion_score': 0,
                'volume_score': 0,
                'intensity_score': 0,
                'consistency_score': 0,
                'final_score': 0,
                'feedback_summary': 'No exercises were planned for this workout.',
            },
        )
        session.total_score = 0
        session.save(update_fields=['total_score'])
        return score_obj

    completion_scores = []
    volume_scores = []
    intensity_scores = []
    exercises_done = 0

    for planned in planned_exercises:
        actual = actual_entries.get(planned.name.lower())
        ex_scores = calculate_exercise_score(planned, actual)
        completion_scores.append(ex_scores['completion_score'])
        volume_scores.append(ex_scores['volume_score'])
        intensity_scores.append(ex_scores['intensity_score'])
        if actual and not actual.was_skipped:
            exercises_done += 1

    avg_completion = sum(completion_scores) / len(completion_scores) if completion_scores else 0
    avg_volume = sum(volume_scores) / len(volume_scores) if volume_scores else 0
    avg_intensity = sum(intensity_scores) / len(intensity_scores) if intensity_scores else 0

    # Consistency score: fraction of planned exercises actually performed
    total_planned = len(planned_exercises)
    consistency = (exercises_done / total_planned) * 100 if total_planned > 0 else 0

    # Session was marked skipped entirely?
    if session.status == 'skipped':
        avg_completion = 0
        avg_volume = 0
        avg_intensity = 0
        consistency = 0

    # Final composite: completion 30%, volume 25%, intensity 20%, consistency 25%
    final = (
        avg_completion * 0.30
        + avg_volume * 0.25
        + avg_intensity * 0.20
        + consistency * 0.25
    )
    final = max(0.0, min(final, 100.0))

    # --- Feedback summary --------------------------------------------------
    feedback_parts = []
    if final >= 90:
        feedback_parts.append("Outstanding workout! You crushed every target.")
    elif final >= 75:
        feedback_parts.append("Great session — solid effort across the board.")
    elif final >= 50:
        feedback_parts.append("Decent session, but there's room for improvement.")
    else:
        feedback_parts.append("This one was tough. Don't worry — consistency matters more than perfection.")

    if consistency < 80 and total_planned > 0:
        skipped = total_planned - exercises_done
        feedback_parts.append(
            f"You skipped {skipped} of {total_planned} exercises. "
            "Try to complete more next time."
        )
    if avg_volume < 70:
        feedback_parts.append(
            "Your training volume was below target. Consider increasing sets or reps."
        )
    if avg_intensity > 110:
        feedback_parts.append(
            "You exceeded the planned intensity — make sure you're recovering adequately."
        )

    feedback_summary = ' '.join(feedback_parts)

    # Persist
    score_obj, _ = SessionScore.objects.update_or_create(
        session=session,
        defaults={
            'completion_score': round(avg_completion, 2),
            'volume_score': round(avg_volume, 2),
            'intensity_score': round(avg_intensity, 2),
            'consistency_score': round(consistency, 2),
            'final_score': round(final, 2),
            'feedback_summary': feedback_summary,
        },
    )

    session.total_score = round(final, 2)
    session.save(update_fields=['total_score'])

    return score_obj


# ---------------------------------------------------------------------------
#  Weekly report & improvement suggestions
# ---------------------------------------------------------------------------

def generate_weekly_report(user, plan, week_number):
    """
    Aggregate session scores for a given week, persist a
    WeeklyPerformanceReport, and generate Improvement suggestions.

    Returns the WeeklyPerformanceReport instance.
    """
    try:
        week_schedule = WeeklySchedule.objects.get(plan=plan, week_number=week_number)
    except WeeklySchedule.DoesNotExist:
        return None

    daily_workouts = week_schedule.daily_workouts.all()
    planned_count = daily_workouts.count()

    # Gather sessions for this week's daily workouts
    sessions = WorkoutSession.objects.filter(
        user=user,
        plan=plan,
        scheduled_workout__in=daily_workouts,
    )

    completed_count = sessions.filter(status='completed').count()
    partial_count = sessions.filter(status='partial').count()
    skipped_count = sessions.filter(status='skipped').count()
    total_logged = sessions.count()

    # Sessions that were never logged at all count as skipped
    unlogged = planned_count - total_logged
    skipped_count += unlogged

    # Average score across completed + partial sessions
    scored_sessions = sessions.exclude(status='skipped')
    scores = [s.total_score for s in scored_sessions if s.total_score is not None]
    avg_score = sum(scores) / len(scores) if scores else 0.0

    # Adherence
    adherence = ((completed_count + partial_count) / planned_count * 100) if planned_count > 0 else 0.0

    # Volume change: compare to previous week if available
    volume_change = 0.0
    if week_number > 1:
        prev_sessions = WorkoutSession.objects.filter(
            user=user,
            plan=plan,
            scheduled_workout__weekly_schedule__week_number=week_number - 1,
        ).exclude(status='skipped')
        prev_scores = [s.total_score for s in prev_sessions if s.total_score is not None]
        prev_avg = sum(prev_scores) / len(prev_scores) if prev_scores else 0
        if prev_avg > 0:
            volume_change = ((avg_score - prev_avg) / prev_avg) * 100

    # Recovery flags
    recovery_flags = []
    if avg_score < 50 and completed_count > 0:
        recovery_flags.append('Performance significantly below targets — consider a deload.')
    if skipped_count >= planned_count * 0.5 and planned_count > 0:
        recovery_flags.append('More than half of workouts missed — check schedule or motivation.')
    # Check for declining intensity across sessions
    if len(scores) >= 3 and all(scores[i] > scores[i + 1] for i in range(len(scores) - 1)):
        recovery_flags.append('Scores are declining session-over-session — possible overtraining.')

    # AI summary (template-based)
    summary_parts = [
        f"Week {week_number} Summary for {plan.title}:",
        f"You completed {completed_count} of {planned_count} planned workouts "
        f"({adherence:.0f}% adherence).",
    ]
    if partial_count > 0:
        summary_parts.append(f"{partial_count} session(s) were partially completed.")
    if skipped_count > 0:
        summary_parts.append(f"{skipped_count} session(s) were skipped or not logged.")

    if avg_score >= 85:
        summary_parts.append(
            f"Average score: {avg_score:.1f}/100 — Excellent work! "
            "You're consistently hitting your targets."
        )
    elif avg_score >= 65:
        summary_parts.append(
            f"Average score: {avg_score:.1f}/100 — Good progress. "
            "Focus on completing full sets and reps to push higher."
        )
    elif avg_score > 0:
        summary_parts.append(
            f"Average score: {avg_score:.1f}/100 — There's room to grow. "
            "Prioritise consistency and gradually increase volume."
        )
    else:
        summary_parts.append(
            "No scored sessions this week. Try to log your workouts to track progress."
        )

    if volume_change > 5:
        summary_parts.append(
            f"Volume improved by {volume_change:.1f}% compared to last week — keep it up!"
        )
    elif volume_change < -5:
        summary_parts.append(
            f"Volume dropped by {abs(volume_change):.1f}% compared to last week. "
            "Consider whether you need more rest or a programme adjustment."
        )

    if recovery_flags:
        summary_parts.append("⚠️ Recovery flags: " + "; ".join(recovery_flags))

    ai_summary = "\n".join(summary_parts)

    # Persist report
    report, _ = WeeklyPerformanceReport.objects.update_or_create(
        user=user,
        plan=plan,
        week_number=week_number,
        defaults={
            'planned_workouts': planned_count,
            'completed_workouts': completed_count,
            'skipped_workouts': skipped_count,
            'average_score': round(avg_score, 2),
            'total_volume_change_percent': round(volume_change, 2),
            'adherence_percent': round(adherence, 2),
            'recovery_flags': recovery_flags,
            'ai_summary': ai_summary,
        },
    )

    # -----------------------------------------------------------------------
    #  Generate Improvement suggestions based on session data
    # -----------------------------------------------------------------------
    _generate_improvements(user, plan, week_number, sessions, daily_workouts, avg_score, adherence)

    return report


def _generate_improvements(user, plan, week_number, sessions, daily_workouts, avg_score, adherence):
    """
    Analyse individual exercise performance and create Improvement records.
    """
    next_week = week_number + 1
    today = timezone.now().date()
    from datetime import timedelta
    apply_date = today + timedelta(days=7)

    # Collect per-exercise stats across all sessions this week
    exercise_stats = {}  # {name: {'planned_vol': x, 'actual_vol': y, 'planned_wt': w, 'actual_wt': w}}

    for session in sessions:
        if session.status == 'skipped':
            continue
        planned_map = {
            ex.name.lower(): ex
            for ex in session.scheduled_workout.exercises.all()
        }
        for entry in session.entries.all():
            key = entry.exercise_name.lower()
            if key not in exercise_stats:
                planned = planned_map.get(key)
                exercise_stats[key] = {
                    'name': entry.exercise_name,
                    'planned_vol': (planned.sets or 0) * (planned.reps or 0) if planned else 0,
                    'actual_vol': 0,
                    'planned_wt': planned.weight or 0 if planned else 0,
                    'actual_wts': [],
                    'skipped_count': 0,
                    'session_count': 0,
                    'type': entry.type,
                }

            stats = exercise_stats[key]
            stats['session_count'] += 1
            if entry.was_skipped:
                stats['skipped_count'] += 1
            else:
                stats['actual_vol'] += (entry.sets_completed or 0) * (entry.reps_completed or 0)
                if entry.weight_used:
                    stats['actual_wts'].append(entry.weight_used)

    improvements_created = 0

    for key, stats in exercise_stats.items():
        # Rule 1: Consistently exceeded weight → suggest increase
        if stats['actual_wts'] and stats['planned_wt'] > 0:
            avg_actual_wt = sum(stats['actual_wts']) / len(stats['actual_wts'])
            if avg_actual_wt >= stats['planned_wt'] * 1.05:
                new_weight = round(stats['planned_wt'] * 1.10, 1)
                Improvement.objects.create(
                    plan=plan,
                    week_number=next_week,
                    date_to_apply=apply_date,
                    target_type='exercise',
                    target_name=stats['name'],
                    change_type='increase_weight',
                    old_value=f"{stats['planned_wt']} kg",
                    new_value=f"{new_weight} kg",
                    reason=(
                        f"You consistently lifted above the planned weight for {stats['name']}. "
                        "Increasing by ~10% to keep progressive overload."
                    ),
                    priority=80,
                )
                improvements_created += 1

        # Rule 2: Volume far below target → reduce volume
        if stats['planned_vol'] > 0 and stats['session_count'] > 0:
            avg_actual = stats['actual_vol'] / stats['session_count']
            ratio = avg_actual / stats['planned_vol'] if stats['planned_vol'] else 1
            if ratio < 0.50:
                Improvement.objects.create(
                    plan=plan,
                    week_number=next_week,
                    date_to_apply=apply_date,
                    target_type='exercise',
                    target_name=stats['name'],
                    change_type='reduce_volume',
                    old_value=f"{stats['planned_vol']} total reps",
                    new_value=f"{int(stats['planned_vol'] * 0.75)} total reps",
                    reason=(
                        f"You completed less than 50% of planned volume for {stats['name']}. "
                        "Reducing target by 25% so it's more achievable."
                    ),
                    priority=70,
                )
                improvements_created += 1

        # Rule 3: Exercise always skipped → swap it
        if stats['skipped_count'] > 0 and stats['skipped_count'] == stats['session_count']:
            Improvement.objects.create(
                plan=plan,
                week_number=next_week,
                date_to_apply=apply_date,
                target_type='exercise',
                target_name=stats['name'],
                change_type='swap_exercise',
                old_value=stats['name'],
                new_value='Alternative exercise (see notes)',
                reason=(
                    f"You skipped {stats['name']} every time it was scheduled. "
                    "Consider swapping it for an alternative that targets the same muscle group."
                ),
                priority=60,
            )
            improvements_created += 1

    # Rule 4: Low adherence → add rest day suggestion at plan level
    if adherence < 60:
        Improvement.objects.create(
            plan=plan,
            week_number=next_week,
            date_to_apply=apply_date,
            target_type='plan',
            target_name=plan.title,
            change_type='add_rest',
            old_value='',
            new_value='Add an extra rest day',
            reason=(
                f"Weekly adherence was only {adherence:.0f}%. "
                "Adding rest or reducing workout frequency may help you stay on track."
            ),
            priority=90,
        )

    # Rule 5: High performance → increase intensity globally
    if avg_score >= 90:
        Improvement.objects.create(
            plan=plan,
            week_number=next_week,
            date_to_apply=apply_date,
            target_type='week',
            target_name=f'Week {next_week}',
            change_type='change_intensity',
            old_value='Current intensity',
            new_value='Increase intensity by 5-10%',
            reason=(
                f"Your average score was {avg_score:.0f}/100 — outstanding! "
                "You're ready for a bump in intensity to continue progressing."
            ),
            priority=75,
        )
