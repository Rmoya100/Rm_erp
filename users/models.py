from django.db import models
from django.contrib.auth.models import AbstractUser


class User(AbstractUser):
    # AbstractUser ya incluye: id (PK), username, password, email,
    # first_name, last_name, is_staff, is_active, date_joined, etc.

    class Meta:
        db_table = 'users'
        verbose_name = 'Usuario'
        verbose_name_plural = 'Usuarios'

    def __str__(self):
        return self.username


class Role(models.Model):
    PERMISSION_CHOICES = [
        (0, 'No access'),
        (1, 'View only'),
        (2, 'Create and modify'),
    ]
    role_name = models.CharField(max_length=50, primary_key=True)
    customers = models.IntegerField(choices=PERMISSION_CHOICES, default=0)
    suppliers = models.IntegerField(choices=PERMISSION_CHOICES, default=0)
    materials = models.IntegerField(choices=PERMISSION_CHOICES, default=0)
    purchases = models.IntegerField(choices=PERMISSION_CHOICES, default=0)
    sales = models.IntegerField(choices=PERMISSION_CHOICES, default=0)
    inventory = models.IntegerField(choices=PERMISSION_CHOICES, default=0)
    accounting = models.IntegerField(choices=PERMISSION_CHOICES, default=0)
    reporting = models.IntegerField(choices=PERMISSION_CHOICES, default=0)

    class Meta:
        db_table = 'roles'
        verbose_name = 'Role'
        verbose_name_plural = 'Roles'

    def __str__(self):
        return self.role_name


class UserRole(models.Model):
    # Renombrado de user_id → user para evitar la columna user_id_id en BD
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    role = models.ForeignKey(Role, on_delete=models.CASCADE)

    class Meta:
        db_table = 'user_roles'
        verbose_name = 'User Role'
        verbose_name_plural = 'User Roles'
        unique_together = ('user', 'role')

    def __str__(self):
        return f'{self.user.username} - {self.role.role_name}'

    
    


