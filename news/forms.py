from django import forms
from .models import UserProfile, Topic, Source


class UserProfileForm(forms.ModelForm):
    topics = forms.ModelMultipleChoiceField(queryset=Topic.objects.all(), required=False, widget=forms.CheckboxSelectMultiple)
    sources = forms.ModelMultipleChoiceField(queryset=Source.objects.all(), required=False, widget=forms.CheckboxSelectMultiple)

    class Meta:
        model = UserProfile
        fields = ('topics', 'sources')
