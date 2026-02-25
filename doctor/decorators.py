from django.contrib.auth.decorators import user_passes_test


def doctor_required(view_func):
    def is_doctor(user):
        return user.is_authenticated and hasattr(user, "opddoctor")

    return user_passes_test(is_doctor, login_url="login")(view_func)
