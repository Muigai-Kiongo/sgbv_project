from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from reporting.models import CaseReport, Evidence
from .models import UserActivity
from django.db.models import Count



@login_required
def user_activity_dashboard(request):
    # Recent actions (all users or just current user?)
    recent_activities = (
        UserActivity.objects
        .filter(user=request.user)  # limit to logged-in user
        .order_by('-timestamp')[:10]
    )

    # Submissions by the logged-in user
    user_submissions = CaseReport.objects.filter(reporter=request.user)
    submissions_count = user_submissions.count()
    
    # Reports summary (violence type stats)
    violence_stats = (
        CaseReport.objects
        .values('violence_type')
        .annotate(count=Count('id'))
    )
    resolved_count = CaseReport.objects.filter(is_resolved=True).count()
    unresolved_count = CaseReport.objects.filter(is_resolved=False).count()
    
    context = {
        'recent_activities': recent_activities,
        'submissions_count': submissions_count,
        'user_submissions': user_submissions,
        'violence_stats': violence_stats,
        'resolved_count': resolved_count,
        'unresolved_count': unresolved_count,
    }
    return render(request, 'user_activity_dashboard.html', context)
