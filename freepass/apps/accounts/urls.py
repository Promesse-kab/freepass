# freepass/apps/accounts/urls.py
from django.urls import path
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
# Importer la nouvelle classe de vue
from .views import ChangePasswordView, CurrentUserProfileView 
from .views import LoginView


urlpatterns = [
    # URLs JWT par défaut
    path('token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    
    # Nouvelle URL pour l'utilisateur connecté utilisant la classe
    # Utilisation de .as_view() pour les vues basées sur les classes
    path('profile/', CurrentUserProfileView.as_view(), name='current_user_profile'), 
    path('login/', LoginView.as_view(), name='login'),
    path('change-password/', ChangePasswordView.as_view(), name='change_password'),
]

