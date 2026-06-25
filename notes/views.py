from rest_framework import viewsets, generics, permissions
from .models import Note
from .serializers import NoteSerializer, RegisterSerializer
from django.contrib.auth import get_user_model




User = get_user_model()


class NoteViewSet(viewsets.ModelViewSet):
    queryset = Note.objects.all()
    serializer_class = NoteSerializer
    filterset_fields = ["is_done"]
    search_fields = ["title", "content"]

    def get_queryset(self):
        return Note.objects.filter(owner=self.request.user)
    
    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)


class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = RegisterSerializer
    permission_classes = [permissions.AllowAny]