from django import forms
from .models import Note

class NoteForm(forms.ModelForm):

    class Meta:
        model = Note
        fields = ['subject', 'title', 'description', 'file']

        widgets = {

            'subject': forms.TextInput(attrs={
                'class': 'form-control'
            }),

            'title': forms.TextInput(attrs={
                'class': 'form-control'
            }),

            'description': forms.Textarea(attrs={
                'class': 'form-control'
            }),

            'file': forms.FileInput(attrs={
                'class': 'form-control'
            }),

        }