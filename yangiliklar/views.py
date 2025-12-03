from django.shortcuts import render
from django.http import HttpResponse
from .models import Yangilik,YangilikKategoriyasi

# Create your views here.

def bosh_sahifa(request):
    yangiliklar = Yangilik.objects.all()
    kategoriyalar = YangilikKategoriyasi.objects.all()
    context = {'yangiliklar': yangiliklar, 'kategoriyalar': kategoriyalar, 'title':'Barcha Yangiliklar'}
    
    return render(request, 'bosh_sahifa.html', context)

def kategoriyalar_royxati(request):
    kategoriyalar = YangilikKategoriyasi.objects.all() 
    context = {'kategoriyalar': kategoriyalar, 'title':'Yangiliklar Kategoriyasi'}
    
    return render(request, 'kategoriyalar_royxati.html', context)

def kategoriya_yangiliklari(request, kategoriya_id):
    kategoriya = YangilikKategoriyasi.objects.filter(id=kategoriya_id).first()
    yangiliklar = Yangilik.objects.filter(kategoriya=kategoriya)
    context ={'kategoriya': kategoriya,'yangiliklar': yangiliklar, 'title': f"{kategoriya.nomi} Yangiliklari"}
    
    return render(request, "kategoriya_yangiliklari.html", context)

def yangiliklar_detali(request, yangilik_id):
    yangilik = Yangilik.objects.filter(id=yangilik_id).first()
    context = {'yangilik': yangilik, 'title': yangilik.sarlavha}
    
    return render(request, 'yangilik_detail.html', context)
