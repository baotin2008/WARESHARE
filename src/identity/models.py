"""IC-01 • email identity. Business roles are independent of Django staff flags."""

from django.contrib.auth.models import AbstractUser, BaseUserManager
from django.db import models
from django.db.models.functions import Lower, Trim


class Accounts(BaseUserManager):
    def create_user(self, email, password=None, **fields):
        user = self.model(email=email, **fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, email, password, **fields):
        if not password or not fields.get("is_staff", True) or not fields.get("is_superuser", True):
            raise ValueError("Invalid administrator")
        fields.update(is_staff=True, is_superuser=True)
        return self.create_user(email, password, **fields)

    def get_by_natural_key(self, username):
        return self.get(email=username.strip().lower())


class User(AbstractUser):
    username = first_name = last_name = None
    email = models.EmailField(unique=True)
    full_name = models.CharField(max_length=200)
    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = ["full_name"]
    objects = Accounts()

    class Meta:
        db_table = "user_account"
        constraints = [
            models.CheckConstraint(condition=models.Q(email=Lower(Trim("email"))), name="email_normal")
        ]

    def save(self, *args, **kwargs):
        self.email = self.email.strip().lower()
        super().save(*args, **kwargs)

    def get_full_name(self):
        return self.full_name

    get_short_name = get_full_name
