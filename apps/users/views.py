import json

from rest_framework.permissions import AllowAny
from rest_framework.views import APIView
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

from config.envelope import err, ok

from .serializers import ProfileSerializer, RegisterSerializer, UserPublicSerializer


class RegisterView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = RegisterSerializer(data=request.data)
        if not serializer.is_valid():
            return err(json.dumps(serializer.errors), 400)
        serializer.save()
        return ok({"email": serializer.instance.email})


class MeView(APIView):
    def get(self, request):
        return ok(UserPublicSerializer(request.user).data)

    def patch(self, request):
        serializer = ProfileSerializer(request.user, data=request.data, partial=True)
        if not serializer.is_valid():
            return err(json.dumps(serializer.errors), 400)
        serializer.save()
        return ok(UserPublicSerializer(request.user).data)


class EnvelopeTokenObtainPairView(TokenObtainPairView):
    def post(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        return ok(serializer.validated_data)


class EnvelopeTokenRefreshView(TokenRefreshView):
    def post(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        return ok(serializer.validated_data)
