from rest_framework import serializers
from .models import Job


class JobSerializer(serializers.ModelSerializer):
    employer_name = serializers.CharField(
        source='employer.company_name',
        read_only=True
    )

    class Meta:
        model = Job
        fields = [
            'id',
            'employer_name',
            'title',
            'description',
            'requirements',
            'location',
            'employment_type',
            'salary_min',
            'salary_max',
            'status',
            'application_deadline',
            'created_at',
            'updated_at',
        ]

        read_only_fields = [
            'id',
            'employer_name',
            'created_at',
            'updated_at',
        ]