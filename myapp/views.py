from django.shortcuts import render
from .models import Dake
def qosiw(request,d1,d2):
    result = f'{d1}+{d2}={d1+d2}'
    context = {
        'juwbi':result
    }
    return render(request, 'summa.html', context=context)
def hometda(request):
    oqiwshilar = Dake.objects.all()
    context = {
        'Stundentss':oqiwshilar
    }
    return render(request,'home.html',context=context)

