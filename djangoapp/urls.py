from django.conf.urls.static import static
from django.conf import settings
from django.urls import path
from . import views

app_name = 'djangoapp'
urlpatterns = [
    path('login', views.login_user, name='login'),
    path('logout', views.logout_request, name='logout'),
    path('registration', views.registration, name='registration'),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)