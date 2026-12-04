from django.core.cache import cache
from restaurants.models import*
from django.db.models.signals import post_save, post_delete
from django.dispatch import receiver


@receiver([post_save, post_delete], sender=Restaurant)
def clear_restaurant_cache(sender, **kwargs):
    cache.clear()
    print("Restaurant Cache Clear")

@receiver([post_save, post_delete], sender=MenuItem)
def clear_menuitem_cache(sender, **kwargs):
    cache.clear()
    print("MenuItem cache cleared")

