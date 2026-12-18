
from django.contrib.auth.password_validation import validate_password
from rest_framework import serializers
from .models import User, Candidate
from employers.models import Employer


class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(
        write_only=True,
        validators=[validate_password]
    )

    company_name = serializers.CharField(required=False)
    company_location = serializers.CharField(required=False)
    phone_number = serializers.CharField(required=False)
    location = serializers.CharField(required=False)

    class Meta:
        model = User
        fields = [
            'username', 'email', 'password', 'user_type',
            'company_name', 'company_location',
            'phone_number', 'location'
        ]

    def validate(self, data):
        if data['user_type'] == 'employer':
            if not data.get('company_name'):
                raise serializers.ValidationError(
                    'Company name is required for employers.'
                )
            if not data.get('company_location'):
                raise serializers.ValidationError(
                    'Company location is required for employers.'
                )
        return data

    def create(self, validated_data):
        company_name = validated_data.pop('company_name', None)
        company_location = validated_data.pop('company_location', None)
        phone_number = validated_data.pop('phone_number', '')
        location = validated_data.pop('location', '')

        password = validated_data.pop('password')

        user = User.objects.create_user(
            password=password,
            **validated_data
        )

        if user.user_type == 'candidate':
            Candidate.objects.create(
                user=user,
                phone_number=phone_number,
                location=location
            )
        else:
            Employer.objects.create(
                user=user,
                company_name=company_name,
                location=company_location
            )

        return user
