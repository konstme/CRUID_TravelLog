from django.urls import include, path
from rest_framework.authtoken.views import obtain_auth_token
from rest_framework.routers import DefaultRouter

from .views import (
    CommentViewSet,
    DestinationViewSet,
    TravelPostViewSet,
)

router_v1 = DefaultRouter()
router_v1.register('posts', TravelPostViewSet, basename='posts')
router_v1.register(
    'destinations',
    DestinationViewSet,
    basename='destinations'
)
router_v1.register(
    r'posts/(?P<post_id>\d+)/comments',
    CommentViewSet,
    basename='comments'
)

urlpatterns = [
    path('v1/api-token-auth/', obtain_auth_token),
    path('v1/', include(router_v1.urls)),
]
