from django.contrib.auth.forms import UserCreationForm, UserChangeForm
from .models import User


class CreateAccount(UserCreationForm):
    class Meta:
        model = User
        fields = ("email", "full_name")

    def clean_email(self):
        return self.cleaned_data["email"].strip().lower()


class EditAccount(UserChangeForm):
    class Meta(CreateAccount.Meta):
        fields = ("email", "full_name", "is_active", "password")
