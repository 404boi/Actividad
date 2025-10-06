from django.shortcuts import render

# Create your views here.
def renderTemplate(request):
    return render(request, 'ejerciciosApp/main.html')

def ventana1(request):
    return render(request, 'ejerciciosApp/libros.html')

def ventana2(request):
    return render(request, 'ejerciciosApp/ropa.html')

def ventana3(request):
    return render(request, 'ejerciciosApp/tecnologia.html')
