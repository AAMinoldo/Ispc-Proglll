from django.db.models.signals import post_save
from django.dispatch import receiver
from django.contrib.auth.models import User
from .models import UserProfile
import secrets

# cada vez que se crea un User
# se crea automáticamente un UserProfile


@receiver(post_save, sender=User)
def create_user_profile(sender, instance, created, **Kwargs):
    if created:
        UserProfile.objects.create(
            user=instance,
            encrypted_info=secrets.token_hex(16)
            )


# Si encrypted_info debe ser obligatorio(models), no puede ser NULL.
# Pero sí puede ser una cadena vacía "" o un valor placeholder.