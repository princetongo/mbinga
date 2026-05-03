from django import forms
from django.core.exceptions import ValidationError
from datetime import date
from .models import Profile, ProfilePhoto


class ProfileForm(forms.ModelForm):
    birth_date = forms.DateField(
        widget=forms.DateInput(attrs={'type': 'date'}),  # ✅ no format here
        input_formats=['%Y-%m-%d'],
        required=True
    )

    class Meta:
        model = Profile
        fields = [
            'first_name', 'last_name', 'bio', 'birth_date',
            'gender', 'interested_in', 'location',
            'job_title', 'company', 'education'
        ]
        widgets = {
            'bio': forms.Textarea(attrs={'rows': 4, 'placeholder': 'Tell people about yourself...'}),
            'location': forms.TextInput(attrs={'placeholder': 'City, Country'}),
            'job_title': forms.TextInput(attrs={'placeholder': 'What do you do?'}),
            'company': forms.TextInput(attrs={'placeholder': 'Where do you work?'}),
            'education': forms.TextInput(attrs={'placeholder': 'Where did you study?'}),
        }

    def clean_birth_date(self):
        birth_date = self.cleaned_data.get('birth_date')

        if not birth_date:
            raise ValidationError("Date of birth is required.")

        today = date.today()

        age = today.year - birth_date.year - (
            (today.month, today.day) < (birth_date.month, birth_date.day)
        )

        if age < 18:
            raise ValidationError("You must be at least 18 years old to use this app.")

        return birth_date  # ✅ correctly indented


class PhotoUploadForm(forms.ModelForm):
    class Meta:
        model = ProfilePhoto
        fields = ['image', 'is_primary']
        widgets = {
            'image': forms.FileInput(attrs={'accept': 'image/*'})
        }