from django.db import models
from django.contrib.auth.models import User
from encrypted_model_fields.fields import EncryptedCharField

# Create your models here.

class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    encrypted_info = EncryptedCharField(max_length=100)  # obligatorio
    
    def __str__(self):
        return f"Perfil de {self.user.username}"
    
    
    #si es obligatorio en el sginals no puede ser null
    #fijarse en signal, ya tiene un secrets
