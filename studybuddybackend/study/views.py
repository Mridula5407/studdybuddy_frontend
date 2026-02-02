from rest_framework import generics, viewsets, permissions
from django.contrib.auth.models import User
from .serializers import  RegisterSerializer, SubjectSerializer, StudySessionSerializer
from .models import Subject, StudySession
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import AllowAny
from django.contrib.auth.models import User
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Profile
from .serializers import ProfilesSerializer

from rest_framework.viewsets import ModelViewSet
from .models import Profile
from .serializers import ProfilesSerializer


# Register API
class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = RegisterSerializer


# Subject CRUD
class SubjectViewSet(viewsets.ModelViewSet):
    queryset = Subject.objects.all()                 # return all subjects
    serializer_class = SubjectSerializer
    permission_classes = [permissions.AllowAny]

# Session CRUD
class StudySessionViewSet(viewsets.ModelViewSet):
    serializer_class = StudySessionSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return StudySession.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import IsAuthenticated
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Profile
from .serializers import ProfilesSerializer

class ProfileViewSet(ModelViewSet):
    serializer_class = ProfilesSerializer
    permission_classes = [IsAuthenticated]
    

    def get_queryset(self):
        # Safe because user is authenticated
        return Profile.objects.filter(user=self.request.user)

    @action(detail=False, methods=["get"])
    def me(self, request):
        profile = Profile.objects.get(user=request.user)
        serializer = self.get_serializer(profile)
        return Response(serializer.data)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)
