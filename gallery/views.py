from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .forms import UserRegistrationForm, ImageUploadForm
from .models import UserImage

def register(request):
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, '¡Cuenta creada exitosamente! Ahora puedes iniciar sesión.')
            return redirect('login')
    else:
        form = UserRegistrationForm()
    return render(request, 'gallery/register.html', {'form': form})

@login_required
def dashboard(request):
    if request.method == 'POST':
        form = ImageUploadForm(request.POST, request.FILES)
        if form.is_valid():
            user_image = form.save(commit=False)
            user_image.user = request.user
            user_image.save()
            messages.success(request, '¡Imagen subida exitosamente!')
            return redirect('dashboard')
    else:
        form = ImageUploadForm()
    
    # Retrieve only the current user's images
    images = UserImage.objects.filter(user=request.user).order_by('-uploaded_at')
    
    context = {
        'form': form,
        'images': images,
    }
    return render(request, 'gallery/dashboard.html', context)
