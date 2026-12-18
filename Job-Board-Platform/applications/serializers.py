
from rest_framework import serializers
from .models import Resume, JobApplication


class ResumeSerializer(serializers.ModelSerializer):

    class Meta:
        model = Resume
        fields = [
            'id',
            'title',
            'file',
            'is_default',
            'uploaded_at',
        ]

        read_only_fields = ['id', 'uploaded_at']

    def validate_file(self, value):
        allowed_extensions = ['.pdf', '.doc', '.docx']

        extension = value.name.lower().rsplit('.', 1)[-1]

        if f'.{extension}' not in allowed_extensions:
            raise serializers.ValidationError(
                'Only PDF, DOC and DOCX files are allowed.'
            )

        return value



class JobApplicationSerializer(serializers.ModelSerializer):

    candidate_name = serializers.CharField(
        source='candidate.user.username',
        read_only=True
    )

    job_title = serializers.CharField(
        source='job.title',
        read_only=True
    )

    class Meta:
        model = JobApplication
        fields = [
            'id',
            'job',
            'job_title',
            'candidate_name',
            'resume',
            'cover_letter',
            'status',
            'applied_at',
            'updated_at',
        ]

        read_only_fields = [
            'id',
            'candidate_name',
            'job_title',
            'applied_at',
            'updated_at',
        ]

    def validate(self, data):
        request = self.context.get('request')

        if request and request.user.user_type == 'candidate':
            job = data.get('job')

            if job and JobApplication.objects.filter(
                job=job,
                candidate=request.user.candidate_profile
            ).exists():
                raise serializers.ValidationError(
                    'You have already applied for this job.'
                )

            resume = data.get('resume')

            if resume and resume.candidate != request.user.candidate_profile:
                raise serializers.ValidationError(
                    'You can only use your own resume.'
                )

        return data


    def get_fields(self):
        fields = super().get_fields()
        request = self.context.get('request')

        if request and request.user.is_authenticated:
            if request.user.user_type == 'candidate':
                fields['status'].read_only = True

            elif request.user.user_type == 'employer':
                fields['job'].read_only = True
                fields['resume'].read_only = True

        return fields
