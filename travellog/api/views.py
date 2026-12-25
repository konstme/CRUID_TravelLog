from django.shortcuts import get_object_or_404
from rest_framework import permissions, viewsets

from posts.models import Destination, TravelPost
from .permissions import IsAuthorOrReadOnly
from .serializers import (
    CommentSerializer,
    DestinationSerializer,
    TravelPostSerializer,
)


class DestinationViewSet(viewsets.ReadOnlyModelViewSet):
    """Получение списка направлений и отдельного направления."""

    queryset = Destination.objects.all()
    serializer_class = DestinationSerializer


class TravelPostViewSet(viewsets.ModelViewSet):
    """Управление публикациями о путешествиях."""

    queryset = TravelPost.objects.all()
    serializer_class = TravelPostSerializer
    permission_classes = (
        permissions.IsAuthenticated,
        IsAuthorOrReadOnly,
    )

    def perform_create(self, serializer):
        serializer.save(author=self.request.user)


class CommentViewSet(viewsets.ModelViewSet):
    """Управление комментариями к публикациям."""

    serializer_class = CommentSerializer
    permission_classes = (
        permissions.IsAuthenticated,
        IsAuthorOrReadOnly,
    )

    def get_post(self):
        return get_object_or_404(
            TravelPost,
            pk=self.kwargs['post_id']
        )

    def get_queryset(self):
        return self.get_post().comments.all()

    def perform_create(self, serializer):
        serializer.save(
            author=self.request.user,
            post=self.get_post()
        )
