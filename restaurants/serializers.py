from rest_framework import serializers
from restaurants.models import*
from django.db.models import Count

# MenuItem
class MenuItemSerializer(serializers.ModelSerializer):

    restaurant_id = serializers.PrimaryKeyRelatedField(queryset=Restaurant.objects.all(),source='restaurant',write_only=True)
    menu_item_like_count = serializers.SerializerMethodField()

    def get_menu_item_like_count(self, obj):
        return MenuItemLike.objects.filter(menu_item=obj).count()
    class Meta:
        model = MenuItem
        fields = '__all__'

# Restaurant
class RestaurantSerializer(serializers.ModelSerializer):

    menu_items = MenuItemSerializer(source='menuitem_set',many=True,read_only=True)
    restaurant_like_count = serializers.SerializerMethodField()

    def get_restaurant_like_count(self, obj):
        return RestaurantLike.objects.filter(restaurant=obj).count()
    class Meta:
        model = Restaurant
        fields = '__all__'

# RestaurantLike
class RestaurantLikeSerializer(serializers.ModelSerializer):
    class Meta:
        model = RestaurantLike
        fields = '__all__'
        read_only_fields = ['user','created_at']

# MenuItemLike
class MenuItemLikeSerializer(serializers.ModelSerializer):
    class Meta:
        model=MenuItemLike
        fields='__all__'
        read_only_fields = ['user','created_at']

#MenuItemSave
class MenuItemSaveSerializer(serializers.ModelSerializer):
    class Meta:
        model=MenuItemSave
        fields='__all__'
        read_only_fields = ['user','created_at']

