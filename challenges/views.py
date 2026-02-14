from django.contrib import messages
from django.db.models import Sum
from django.shortcuts import get_object_or_404, redirect, render

from .forms import SubmissionForm
from .models import Challenge, Submission


def home(request):
    challenges = Challenge.objects.filter(is_active=True).select_related('category').order_by('category__name', 'title')
    return render(request, 'challenges/home.html', {'challenges': challenges})


def challenge_detail(request, challenge_id: int):
    challenge = get_object_or_404(Challenge, id=challenge_id, is_active=True)

    if request.method == 'POST':
        form = SubmissionForm(request.POST)
        if form.is_valid():
            flag = form.cleaned_data['flag'].strip()
            is_correct = flag == challenge.flag
            Submission.objects.create(
                challenge=challenge,
                team_name=form.cleaned_data['team_name'].strip(),
                submitted_flag=flag,
                is_correct=is_correct,
            )
            if is_correct:
                messages.success(request, 'Correct flag! Great work.')
            else:
                messages.error(request, 'Incorrect flag. Try again!')
            return redirect('challenge-detail', challenge_id=challenge.id)
    else:
        form = SubmissionForm()

    return render(request, 'challenges/challenge_detail.html', {'challenge': challenge, 'form': form})


def scoreboard(request):
    top_teams = (
        Submission.objects.filter(is_correct=True)
        .values('team_name')
        .annotate(total_points=Sum('challenge__points'))
        .order_by('-total_points', 'team_name')
    )
    return render(request, 'challenges/scoreboard.html', {'top_teams': top_teams})
