from django import forms


class SubmissionForm(forms.Form):
    team_name = forms.CharField(max_length=100)
    flag = forms.CharField(max_length=255)
