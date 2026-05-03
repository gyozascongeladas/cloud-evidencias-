import requests
import socket
from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView
from .forms import UserRegistrationForm, ImageUploadForm
from .models import UserImage

def get_server_data():
    try:
        token_url = "http://169.254.169.254/latest/api/token"
        headers = {"X-aws-ec2-metadata-token-ttl-seconds": "21600"}
        token = requests.put(token_url, headers=headers, timeout=2).text

        req_headers = {"X-aws-ec2-metadata-token": token}
        ip = requests.get("http://169.254.169.254/latest/meta-data/local-ipv4", headers=req_headers, timeout=2).text
        hostname = requests.get("http://169.254.169.254/latest/meta-data/hostname", headers=req_headers, timeout=2).text
        return ip, hostname
    except requests.RequestException:
        return socket.gethostbyname(socket.gethostname()), socket.gethostname()

class CustomLoginView(LoginView):
    template_name = 'registration/login.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        ip, hostname = get_server_data()
        context['server_ip'] = ip
        context['server_hostname'] = hostname
        return context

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
    
    images = UserImage.objects.filter(user=request.user).order_by('-uploaded_at')
    
    context = {
        'form': form,
        'images': images,
    }
    return render(request, 'gallery/dashboard.html', context)
