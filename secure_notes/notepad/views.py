from django.shortcuts import render, redirect
from django.contrib.auth.hashers import make_password
from django.views.decorators.csrf import csrf_exempt
from django.contrib.auth.decorators import login_required
from .models import Note

# FLAW 1: Broken Access Control
# Anyone who visits the URL can see this page.
# FIX: Uncomment the @login_required below
#@login_required
def dashboard(request):
    query = request.GET.get('q', '')
    if query:
        notes = Note.objects.filter(title__icontains=query)
    else:
        # Insecure: We are fetching ALL notes, not just the logged-in user's notes
        notes = Note.objects.all() 
    
    return render(request, 'notepad/dashboard.html', {'notes': notes, 'query': query})

# FLAW 4: Cryptographic Failures
@login_required
def create_note(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        content = request.POST.get('content')
        pin = request.POST.get('backup_pin')
        
        # FLAW 4: Saving the PIN in plain text in the database
        # FIX: Comment out the line below and uncomment the other version
        Note.objects.create(author=request.user, title=title, content=content, backup_pin=pin)
        #Note.objects.create(author=request.user, title=title, content=content, backup_pin=make_password(pin))
        
        return redirect('dashboard')
    return render(request, 'notepad/create_note.html')

# FLAW 5: Cross-Site Request Forgery (CSRF)
# The decorator below actively disables Django's built-in CSRF protection.
@csrf_exempt 
# FIX: Delete or comment out the @csrf_exempt line above!
@login_required
def delete_note(request, note_id):
    if request.method == 'POST':
        note = Note.objects.get(id=note_id)
        note.delete()
    return redirect('dashboard')