
from django.urls import path, include
from rest_framework.routers import DefaultRouter

from .views import ResumeListCreateView, JobApplicationViewSet


router = DefaultRouter()
router.register(
    'applications',
    JobApplicationViewSet,
    basename='application'
)

urlpatterns = [
    path('resumes/', ResumeListCreateView.as_view(), name='resume-list-create'),
    path('', include(router.urls)),
]
