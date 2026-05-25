from django.shortcuts import render, redirect
from .models import Note
from .forms import NoteForm

def home(request):

    notes = Note.objects.all()

    return render(request, 'home.html', {
        'notes': notes
    })


def upload_note(request):

    if request.method == 'POST':

        form = NoteForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():
            form.save()
            return redirect('home')

    else:
        form = NoteForm()

    return render(request, 'upload.html', {
        'form': form
    })