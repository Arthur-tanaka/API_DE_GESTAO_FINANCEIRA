from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.exceptions import ValidationError
from django.contrib.auth.models import User
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError as DjangoValidationError

class RegisterView(APIView):
    permission_classes = []  # Permite acesso sem autenticação
    def post(self, request):
        username = request.data.get("username")
        password = request.data.get("password")

        if not isinstance(username, str) or not username.strip():
            raise ValidationError({"username": ["Informe um usuário válido."]})
        if not isinstance(password, str) or not password:
            raise ValidationError({"password": ["A senha é obrigatória."]})

        try:
            validate_password(password, user=User(username=username))
        except DjangoValidationError as error:
            raise ValidationError({"password": error.messages})

        if User.objects.filter(username=username).exists():
            raise ValidationError({"username": ["Usuário já existe."]})

        user = User.objects.create_user(username=username, password=password)
        user.save()

        return Response({"msg": "Usuário criado com sucesso"}, status=status.HTTP_201_CREATED)
