from django import template

register = template.Library()

@register.filter
def score_color(score):
    """Return Tailwind CSS color class based on score value."""
    try:
        score = float(score)
    except (TypeError, ValueError):
        return 'text-stone-400'
    if score >= 80:
        return 'text-emerald-600'
    elif score >= 50:
        return 'text-amber-500'
    return 'text-rose-600'

@register.filter
def score_bg(score):
    """Return Tailwind CSS background class based on score."""
    try:
        score = float(score)
    except (TypeError, ValueError):
        return 'bg-stone-100'
    if score >= 80:
        return 'bg-emerald-100'
    elif score >= 50:
        return 'bg-amber-100'
    return 'bg-rose-100'

@register.filter
def format_duration(minutes):
    """Format minutes into human-readable duration e.g. 1h 30m."""
    try:
        minutes = int(minutes)
    except (TypeError, ValueError):
        return '—'
    if minutes < 60:
        return f'{minutes}m'
    hours = minutes // 60
    mins = minutes % 60
    if mins == 0:
        return f'{hours}h'
    return f'{hours}h {mins}m'

@register.filter
def day_initial(day_name):
    """Return first letter of day name capitalized."""
    if day_name:
        return day_name[0].upper()
    return '?'

@register.filter
def percentage(value, total):
    """Return percentage of value out of total as integer."""
    try:
        return int((float(value) / float(total)) * 100)
    except (TypeError, ValueError, ZeroDivisionError):
        return 0

@register.filter
def progress_width(value, max_val=100):
    """Return a percentage string for CSS width."""
    try:
        pct = min(100, max(0, float(value) / float(max_val) * 100))
        return f'{pct:.1f}%'
    except (TypeError, ValueError, ZeroDivisionError):
        return '0%'

@register.filter
def percentage_bar_width(value, max_val=100):
    """Return a percentage string for CSS width (alias for progress_width)."""
    return progress_width(value, max_val)

@register.filter
def focus_color(focus):
    """Return Tailwind CSS classes based on workout focus."""
    focus = (focus or '').lower()
    if 'push' in focus:
        return 'bg-rose-100 text-rose-700'
    elif 'pull' in focus:
        return 'bg-blue-100 text-blue-700'
    elif 'leg' in focus:
        return 'bg-emerald-100 text-emerald-700'
    elif 'cardio' in focus or 'run' in focus or 'hiit' in focus:
        return 'bg-amber-100 text-amber-700'
    elif 'full' in focus or 'circuit' in focus:
        return 'bg-purple-100 text-purple-700'
    elif 'core' in focus:
        return 'bg-orange-100 text-orange-700'
    return 'bg-stone-100 text-stone-700'

@register.filter
def type_badge(ex_type):
    """Return badge color classes for exercise type."""
    colors = {
        'strength': 'bg-rose-100 text-rose-700',
        'cardio': 'bg-amber-100 text-amber-700',
        'mobility': 'bg-teal-100 text-teal-700',
        'core': 'bg-purple-100 text-purple-700',
    }
    return colors.get(ex_type, 'bg-stone-100 text-stone-700')

@register.filter
def status_pill(status):
    """Return pill color classes for session status."""
    colors = {
        'completed': 'bg-emerald-100 text-emerald-700',
        'partial': 'bg-amber-100 text-amber-700',
        'skipped': 'bg-rose-100 text-rose-700',
    }
    return colors.get(status, 'bg-stone-100 text-stone-700')

@register.simple_tag
def score_ring_color(score):
    """Return hex color for score ring based on score value."""
    try:
        score = float(score)
    except (TypeError, ValueError):
        return '#94a3b8'
    if score >= 80:
        return '#10B981'
    elif score >= 50:
        return '#F59E0B'
    return '#E11D48'
