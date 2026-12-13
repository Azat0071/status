"""
URL configuration for STATUS_PROJECT project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.conf import settings
from django.conf.urls.static import static
from django.urls import path
from django.views.generic.base import RedirectView
from PRILOJENIA1 import views

admin.site.final_catch_all_view = False

urlpatterns = [
    path('accounts/login/', views.CustomerLoginView.as_view(), name='login'),
    path('accounts/register/', views.customer_register, name='register'),
    path('mee/', views.mee, name='mee'),
    path('accounts/logout/', views.customer_logout, name='logout'),
    path('accounts/profile/', views.customer_profile, name='customer_profile'),
    path('capsule/<int:pk>/', views.featured_look_detail, name='featured_look_detail'),
    path('orders/create/', views.create_order, name='create_order'),
    path('store/select/', views.select_store, name='select_store'),
    path('stock/', views.out_of_stock, name='out_of_stock'),
    path('product/<int:pk>/', views.product_detail, name='product_detail'),
    path('cart/validate/', views.validate_cart, name='validate_cart'),
    path(
        'my_master/profile/',
        admin.site.admin_view(views.admin_profile),
        name='admin_profile',
    ),
    path('nurdoolot', RedirectView.as_view(url='/my_master/', permanent=False)),
    path('nurdoolot/', RedirectView.as_view(url='/my_master/', permanent=False)),
    path('my_master/', admin.site.urls),
    path('collection/', views.collection, name='collection'),
    path('', views.glavnaia_stranisa, name='home'),
]
handler404 = 'PRILOJENIA1.views.custom_page_not_found'


if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

urlpatterns += [
    path(
        '<path:unmatched_path>',
        views.custom_page_not_found_route,
        name='not_found',
    ),
]
