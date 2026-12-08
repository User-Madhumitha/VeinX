"""Rule-based daily routine templates for the VeinX demo assistant."""

from datetime import datetime, time, timedelta


def _format_time(value):
    return value.strftime("%I:%M %p").lstrip("0")


def build_routine(start_time, work_pattern, reminder_interval, focus):
    """Build a general-wellness routine; this is not a clinical recommendation."""
    start = datetime.combine(datetime.today().date(), start_time)
    tasks = [
        {
            "time": _format_time(start),
            "title": "Ease into your day",
            "detail": "Take a moment to choose a pace that feels comfortable for you today.",
        }
    ]

    if work_pattern == "Mostly seated":
        break_times = [start + timedelta(minutes=reminder_interval * index) for index in (1, 2)]
        for moment in break_times:
            tasks.append(
                {
                    "time": _format_time(moment),
                    "title": "Movement break",
                    "detail": "If comfortable, stand, stretch, or take a short walk before returning to your task.",
                }
            )
    elif work_pattern == "Mostly on my feet":
        tasks.append(
            {
                "time": _format_time(start + timedelta(hours=3)),
                "title": "Comfort pause",
                "detail": "When practical, take a short seated rest and notice how you feel.",
            }
        )
    else:
        tasks.append(
            {
                "time": _format_time(start + timedelta(hours=2)),
                "title": "Posture check",
                "detail": "Notice your posture and take a comfortable movement break if useful.",
            }
        )

    focus_details = {
        "Movement breaks": (
            "Add a gentle movement break that fits your day and comfort level."
        ),
        "Mindful check-ins": (
            "Pause briefly and notice how your body feels; there is no need to score or interpret it."
        ),
        "A balanced day": (
            "Take a short pause for water, a stretch, or a few calm breaths—choose what suits you."
        ),
    }
    tasks.append(
        {
            "time": _format_time(start + timedelta(hours=5)),
            "title": focus,
            "detail": focus_details[focus],
        }
    )
    tasks.append(
        {
            "time": _format_time(start + timedelta(hours=10)),
            "title": "Optional evening check-in",
            "detail": "Reflect on how your day felt. The VeinX journal is for personal notes, not diagnosis.",
        }
    )
    return tasks
