from drf_spectacular.utils import (
    extend_schema,
    extend_schema_view,
    OpenApiParameter,
    OpenApiTypes,
)
from django.db.models import Q
from rest_framework import viewsets

from .models import Job
from .serializers import JobSerializer
from .permissions import IsEmployerOrReadOnly

@extend_schema_view(
    list=extend_schema(
        parameters=[
            OpenApiParameter(
                name='search',
                type=OpenApiTypes.STR,
                location=OpenApiParameter.QUERY,
                description='Search by job title, description or company name.',
            ),
            OpenApiParameter(
                name='location',
                type=OpenApiTypes.STR,
                location=OpenApiParameter.QUERY,
                description='Filter jobs by location.',
            ),
            OpenApiParameter(
                name='employment_type',
                type=OpenApiTypes.STR,
                location=OpenApiParameter.QUERY,
                description='Filter by employment type.',
                enum=['full_time', 'part_time', 'contract', 'internship', 'remote'],
            ),
            OpenApiParameter(
                name='status',
                type=OpenApiTypes.STR,
                location=OpenApiParameter.QUERY,
                description='Filter by job status.',
                enum=['open', 'closed'],
            ),
        ]
    )
)

class JobViewSet(viewsets.ModelViewSet):

    serializer_class = JobSerializer
    permission_classes = [IsEmployerOrReadOnly]

    def get_queryset(self):

        user = self.request.user

        # Employers can see and manage only their own jobs.
        if (
            user.is_authenticated
            and user.user_type == 'employer'
            and hasattr(user, 'employer_profile')
        ):
            queryset = Job.objects.filter(
                employer=user.employer_profile
            )
        else:
            # Other visitors can browse open jobs.
            queryset = Job.objects.filter(status='open')

        # Search by job title, description or company name.
        search = self.request.query_params.get('search')

        if search:
            queryset = queryset.filter(
                Q(title__icontains=search)
                | Q(description__icontains=search)
                | Q(employer__company_name__icontains=search)
            )

        # Filter by location.
        location = self.request.query_params.get('location')

        if location:
            queryset = queryset.filter(
                location__icontains=location
            )

        # Filter by employment type.
        employment_type = self.request.query_params.get(
            'employment_type'
        )

        if employment_type:
            queryset = queryset.filter(
                employment_type=employment_type
            )

        # Filter by job status.
        status_filter = self.request.query_params.get('status')

        if status_filter:
            queryset = queryset.filter(
                status=status_filter
            )

        return queryset.order_by('-created_at')

    def perform_create(self, serializer):
        serializer.save(
            employer=self.request.user.employer_profile
        )