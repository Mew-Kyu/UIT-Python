from django.urls import path
from . import views

urlpatterns = [
    path('api_tinh_luong_ht', views.api_tinh_luong_ht, name='api_tinh_luong_ht'),
    path('api_get_ds_nv', views.api_get_ds_nv, name='api_get_ds_nv'),
    path('api_nhanvien', views.api_nhanvien, name='api_nhanvien'),
    path('index', views.index, name='index'),
]