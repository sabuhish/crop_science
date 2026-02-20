from rest_framework import generics, permissions, status
from rest_framework.response import Response
from rest_framework_simplejwt.tokens import RefreshToken

from .serializers import LogoutSerializer, RegisterSerializer


class RegisterView(generics.CreateAPIView):
	serializer_class = RegisterSerializer
	permission_classes = [permissions.AllowAny]


class LogoutView(generics.GenericAPIView):
	serializer_class = LogoutSerializer

	def post(self, request):
		serializer = self.get_serializer(data=request.data)
		serializer.is_valid(raise_exception=True)
		try:
			token = RefreshToken(serializer.validated_data["refresh"])
			token.blacklist()
		except Exception:
			return Response(
				{"detail": "Invalid or expired token."},
				status=status.HTTP_400_BAD_REQUEST,
			)
		return Response(status=status.HTTP_204_NO_CONTENT)
