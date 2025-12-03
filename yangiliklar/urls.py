from django.urls import path 
from .views import bosh_sahifa,kategoriyalar_royxati,kategoriya_yangiliklari,yangiliklar_detali

urlpatterns = [
    path('', bosh_sahifa, name='yangiliklar_bosh_sahifa'),
    path('kategoriyalar/', kategoriyalar_royxati, name = 'kategoriyalar_royxati'),
    path('kategoriya/<int:kategoriya_id>/', kategoriya_yangiliklari, name='kategoriya_yangiliklari'),
    path('yangilik/<int:yangilik_id>/', yangiliklar_detali, name='yangiliklar_detali'),
]
