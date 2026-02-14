from django.test import TestCase
from django.urls import reverse

from .models import Category, Challenge, Submission


class ChallengeViewsTests(TestCase):
    def setUp(self):
        self.category = Category.objects.create(name='Web')
        self.challenge = Challenge.objects.create(
            title='SQLi Warmup',
            description='Find the admin password.',
            category=self.category,
            points=100,
            flag='CTF{test_flag}',
        )

    def test_home_page_lists_challenges(self):
        response = self.client.get(reverse('home'))
        self.assertContains(response, 'SQLi Warmup')

    def test_correct_submission_creates_correct_record(self):
        response = self.client.post(
            reverse('challenge-detail', kwargs={'challenge_id': self.challenge.id}),
            {'team_name': 'BlueTeam', 'flag': 'CTF{test_flag}'},
            follow=True,
        )
        self.assertContains(response, 'Correct flag!')
        submission = Submission.objects.get(team_name='BlueTeam')
        self.assertTrue(submission.is_correct)

    def test_scoreboard_shows_team_points(self):
        Submission.objects.create(
            challenge=self.challenge,
            team_name='RedTeam',
            submitted_flag='CTF{test_flag}',
            is_correct=True,
        )
        response = self.client.get(reverse('scoreboard'))
        self.assertContains(response, 'RedTeam')
        self.assertContains(response, '100')
