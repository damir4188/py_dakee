
from django.contrib import admin
from django.urls import path
from myapp.views import qosiw,hometda

urlpatterns = [
    path('admin/', admin.site.urls),
    path('summa/<int:d1>/<int:d2>/',qosiw,name='qosindi'),
    path('',hometda, name='home')
]
