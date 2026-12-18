
from rest_framework import generics, viewsets
from rest_framework.parsers import MultiPartParser, FormParser
from rest_framework.exceptions import ValidationError

from .models import Resume, JobApplication
from .serializers import ResumeSerializer, JobApplicationSerializer
from .permissions import IsCandidate, IsCandidateOrEmployer


class ResumeListCreateView(generics.ListCreateAPIView):

    serializer_class = ResumeSerializer
    permission_classes = [IsCandidate]
    parser_classes = [MultiPartParser, FormParser]

    def get_queryset(self):
        return Resume.objects.filter(
            candidate=self.request.user.candidate_profile
        )

    def perform_create(self, serializer):
        serializer.save(
            candidate=self.request.user.candidate_profile
        )


class JobApplicationViewSet(viewsets.ModelViewSet):

    serializer_class = JobApplicationSerializer
    permission_classes = [IsCandidateOrEmployer]

    def get_queryset(self):
        user = self.request.user

        if user.user_type == 'candidate':
            return JobApplication.objects.filter(
                candidate=user.candidate_profile
            ).select_related('job', 'candidate__user')

        if user.user_type == 'employer':
            return JobApplication.objects.filter(
                job__employer=user.employer_profile
            ).select_related('job', 'candidate__user')

        return JobApplication.objects.none()

    def perform_create(self, serializer):
        if self.request.user.user_type != 'candidate':
            raise ValidationError(
                'Only candidates can apply for jobs.'
            )

        serializer.save(
            candidate=self.request.user.candidate_profile,
            status='pending'
        )
