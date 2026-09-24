from django.shortcuts import render, redirect
from django.http import HttpResponse
from utils import limpiar_texto
from django.contrib.auth import authenticate, login
from django.contrib.auth.decorators import login_required



def index(request):
    return render(request,"code.html",{})

@login_required
def home_view(request):
    contexto = {'usuario': request.user}
    return render(request, 'home.html', contexto)

def login_wiew(request):
    if request.method == 'POST':
        usuario_input = request.POST.get('username')
        password_input = request.POST.get('password')
        user = authenticate(request,username=usuario_input,password=password_input)

        if user is not None:
            login(request, user)
            return redirect('home')
        else:
            return render(request,'code.html', {'error':'Usuario o contraseña incorrecta'})
        
    return render(request, 'code.html')

"""def get (request):
    hola = "B I E N V E N I D O"
    texto = limpiar_texto(hola)
    return HttpResponse(texto.encode("utf-8"), content_type="text/plain")"""

