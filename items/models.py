
from django.db import models
from django.contrib.auth.models import User


class Item(models.Model):

    ITEM_TYPE_CHOICES = [
        ('LOST', 'Lost'),
        ('FOUND', 'Found'),
    ]

    CATEGORY_CHOICES = [
        ('ELECTRONICS', 'Electronics'),
        ('PERSONAL', 'Personal Items'),
        ('DOCUMENTS', 'Documents'),
        ('ACCESSORIES', 'Accessories'),
        ('CLOTHING', 'Clothing'),
        ('OTHERS', 'Others'),
    ]

    STATUS_CHOICES = [
        ('ACTIVE', 'Active'),
        ('RETURNED', 'Returned'),
    ]

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='items'
    )

    title = models.CharField(max_length=200)

    item_type = models.CharField(
        max_length=10,
        choices=ITEM_TYPE_CHOICES
    )

    category = models.CharField(
        max_length=20,
        choices=CATEGORY_CHOICES
    )

    description = models.TextField()

    location = models.CharField(max_length=255)

    date = models.DateField()

    image = models.ImageField(
        upload_to='items/',
        blank=True,
        null=True
    )

    contact_email = models.EmailField()

    status = models.CharField(
        max_length=10,
        choices=STATUS_CHOICES,
        default='ACTIVE'
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title} - {self.item_type}"
class Profile(models.Model):
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name='profile'
    )
    phone = models.CharField(max_length=15, blank=True)
    location = models.CharField(max_length=255, blank=True)
    bio = models.TextField(blank=True)

    image = models.ImageField(
        upload_to='profiles/',
        blank=True,
        null=True
    )

    def __str__(self):
        return f"{self.user.username}'s Profile"
    
    
class PasswordResetOTP(models.Model):
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE
    )
    otp_hash = models.CharField(max_length=128)
    created_at = models.DateTimeField(auto_now=True)
    expires_at = models.DateTimeField()

    def __str__(self):
        return f"OTP for {self.user.username}"
