from django import forms
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.contrib.auth.models import User


class LoginForm(AuthenticationForm):
    """Login form with placeholders that match the design."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["username"].widget.attrs.update(
            {"placeholder": "Username :", "autofocus": True}
        )
        self.fields["password"].widget.attrs.update({"placeholder": "Password :"})


class RegisterForm(UserCreationForm):
    agree = forms.BooleanField(
        required=True,
        label="I agree to the Terms and Conditions",
        error_messages={"required": "You need to accept the terms to sign up."},
    )

    class Meta:
        model = User
        fields = ("username",)

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["username"].widget.attrs.update(
            {"placeholder": "Username :", "autofocus": True}
        )
        self.fields["password1"].widget.attrs.update({"placeholder": "Password"})
        self.fields["password2"].widget.attrs.update(
            {"placeholder": "Confirm Password :"}
        )
        # Hide Django's long default help texts; errors still show.
        for field in self.fields.values():
            field.help_text = ""
