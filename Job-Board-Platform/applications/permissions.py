from rest_framework.permissions import BasePermission, SAFE_METHODS


class IsCandidate(BasePermission):
    def has_permission(self, request, view):
        return (
            request.user.is_authenticated
            and request.user.user_type == 'candidate'
            and hasattr(request.user, 'candidate_profile')
        )


class IsCandidateOrEmployer(BasePermission):
    def has_permission(self, request, view):
        if not request.user.is_authenticated:
            return False

        if request.user.user_type == 'candidate':
            return hasattr(request.user, 'candidate_profile')

        if request.user.user_type == 'employer':
            return hasattr(request.user, 'employer_profile')

        return False

    def has_object_permission(self, request, view, obj):
        if request.user.user_type == 'candidate':
            return (
                request.method in SAFE_METHODS
                and obj.candidate.user == request.user
            )

        if request.user.user_type == 'employer':
            return obj.job.employer.user == request.user

        return False