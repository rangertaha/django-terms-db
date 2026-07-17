from django.urls import include, path, re_path
from rest_framework import routers

from .views import (
    CategoryAPIViewSet,
    TermAPIViewSet,
    TermViewAlphabetList,
    TermViewDetail,
    TermViewList,
)

router = routers.DefaultRouter()
router.register(r"terms", TermAPIViewSet, basename="api-term")
router.register(r"categories", CategoryAPIViewSet, basename="api-category")


urlpatterns = [
    path("api/", include(router.urls)),
    path("", TermViewList.as_view(), name="term-list"),
    re_path(
        r"^(?P<alphabet>\D)$", TermViewAlphabetList.as_view(), name="term-alphabet-list"
    ),
    re_path(r"^detail/(?P<pk>\d+)/(.*)$", TermViewDetail.as_view(), name="term-detail"),
]
