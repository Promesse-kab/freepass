# freepass/apps/accounts/serializers.py
from rest_framework import serializers
from django.contrib.auth import get_user_model

User = get_user_model()

class UserSerializer(serializers.ModelSerializer):
    # Champ calculé pour afficher le nom complet du rôle
    role_display = serializers.CharField(source='get_role_display', read_only=True)

    class Meta:
        model = User
        fields = ('id', 'username', 'email', 'first_name', 'last_name', 'role', 'role_display')
        read_only_fields = ('role_display',) # Le rôle est un choix fixe, la version display est en lecture seule
        extra_kwargs = {
            'password': {'write_only': True}  # Le mot de passe ne doit pas être lu
        }
    def create(self, validated_data):
        password = validated_data.pop('password', None)
        user = super().create(validated_data)
        if password:
            user.set_password(password)
            user.save()
        return user 
    
    def update(self, instance, validated_data):
        password = validated_data.pop('password', None)
        user = super().update(instance, validated_data)
        if password:
            user.set_password(password)
            user.save()
        return user
    
class UserRegistrationSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ('username', 'email', 'first_name', 'last_name', 'password', 'role')

    def create(self, validated_data):
        password = validated_data.pop('password')
        user = User(**validated_data)
        user.set_password(password)
        user.save()
        return user 
    
class UserLoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)   
    remember_me = serializers.BooleanField(default=False)
    class Meta:
        fields = ('username', 'password', 'remember_me')
    
class PasswordChangeSerializer(serializers.Serializer):
    old_password = serializers.CharField(write_only=True)
    new_password = serializers.CharField(write_only=True)

    class Meta:
        fields = ('old_password', 'new_password')   

class PasswordResetSerializer(serializers.Serializer):
    email = serializers.EmailField()

    class Meta:
        fields = ('email',)         

class PasswordResetConfirmSerializer(serializers.Serializer):
    new_password = serializers.CharField(write_only=True)
    token = serializers.CharField()

    class Meta:
        fields = ('new_password', 'token')      

class ProfileSerializer(serializers.ModelSerializer): 
    # Assurez-vous d'ajouter le champ role_display ici si vous en avez besoin,
    # car il n'est pas dans votre ProfileSerializer fourni initialement.
    role_display = serializers.CharField(source='get_role_display', read_only=True)
    
    class Meta:
        model = User
        # Ajoutez role_display aux champs
        fields = ('id', 'username', 'email', 'first_name', 'last_name', 'role', 'role_display')
        # Ces champs ne peuvent pas être changés ici, mais peuvent être lus.
        read_only_fields = ('id', 'username', 'email', 'role', 'role_display') 
        
    def update(self, instance, validated_data):
        instance.first_name = validated_data.get('first_name', instance.first_name)
        instance.last_name = validated_data.get('last_name', instance.last_name)
        instance.save()
        return instance
    
class UserListSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ('id', 'username', 'email', 'first_name', 'last_name', 'role') 
        read_only_fields = ('id', 'username', 'email', 'first_name', 'last_name', 'role')

