from django.urls import path
from .views import ProfileView,Logout, upgrade_me

urlpatterns = [
    path('profile/', ProfileView.as_view(), name='profile'),
    path('logout/', Logout.as_view(), name='logout_'),
    path('upgrade/', upgrade_me, name = 'upgrade_to_author')
]