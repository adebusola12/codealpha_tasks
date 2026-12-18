from rest_framework.permissions import BasePermission, SAFE_METHODS


class IsEmployerOrReadOnly(BasePermission):

    def has_permission(self, request, view):

        # Anyone can view job listings.
        if request.method in SAFE_METHODS:
            return True

        # Only authenticated employers can create or manage jobs.
        return (
            request.user.is_authenticated
            and request.user.user_type == 'employer'
            and hasattr(request.user, 'employer_profile')
        )

    def has_object_permission(self, request, view, obj):

        # Anyone can view an individual job.
        if request.method in SAFE_METHODS:
            return True

        # Employers can only modify their own job listings.
        return obj.employer.user == request.user