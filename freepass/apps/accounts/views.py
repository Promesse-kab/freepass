# freepass/apps/accounts/views.py
from django.contrib.auth import authenticate, get_user_model
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status, generics, permissions
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework_simplejwt.views import TokenRefreshView
from .serializers import (
    UserLoginSerializer,
    UserSerializer,
    ProfileSerializer,
    PasswordChangeSerializer
)

User = get_user_model()

# -------------------------------
# Login et JWT
# -------------------------------
class LoginView(APIView):
    """
    Endpoint: POST /api/auth/login/
    Authentifie un utilisateur et retourne access + refresh + info user
    """
    permission_classes = [AllowAny]
    def post(self, request):
        serializer = UserLoginSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        username = serializer.validated_data['username']
        password = serializer.validated_data['password']

        user = authenticate(username=username, password=password)
        if not user:
            return Response({'detail': 'Identifiants invalides'}, status=status.HTTP_401_UNAUTHORIZED)

        refresh = RefreshToken.for_user(user)
        user_data = UserSerializer(user).data

        return Response({
            'access': str(refresh.access_token),
            'refresh': str(refresh),
            'user': user_data
        })


# -------------------------------
# Refresh Token
# -------------------------------
class RefreshTokenView(TokenRefreshView):
    """
    Endpoint: POST /api/auth/token/refresh/
    Reçoit le refresh token et retourne un nouvel access token
    """
    pass  # On utilise directement la vue SimpleJWT


# -------------------------------
# Profil utilisateur courant
# -------------------------------
class CurrentUserProfileView(generics.RetrieveUpdateAPIView):
    """
    GET / PATCH / PUT
    Récupère et met à jour le profil de l'utilisateur connecté
    """
    serializer_class = ProfileSerializer
    permission_classes = [IsAuthenticated]

    def get_object(self):
        return self.request.user


# -------------------------------
# Changement de mot de passe
# -------------------------------
class ChangePasswordView(APIView):
    """
    POST /api/auth/change-password/
    Permet à un utilisateur connecté de changer son mot de passe
    """
    permission_classes = [IsAuthenticated]

    def post(self, request):
        serializer = PasswordChangeSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        user = request.user
        old_password = serializer.validated_data['old_password']
        new_password = serializer.validated_data['new_password']

        if not user.check_password(old_password):
            return Response({'detail': 'Ancien mot de passe incorrect'}, status=status.HTTP_400_BAD_REQUEST)

        user.set_password(new_password)
        user.save()
        return Response({'detail': 'Mot de passe mis à jour avec succès'}, status=status.HTTP_200_OK)
