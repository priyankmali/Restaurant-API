from django.urls import path
from restaurants.views import*

urlpatterns=[

    # Restaurant
    path('getPostRestaurant/',getPostRestaurant.as_view(),name='getPostRestaurant'),
    path('gByIDPuPatDel_Restaurant/<int:id>/',gByIDPuPatDel_Restaurant.as_view(),name='gByIDPuPatDel_Restaurant'),

    # MenuItem
    path('getPostMenuItem/',getPostMenuItem.as_view(),name='getPostMenuItem'),
    path('gByIDPuPatDel_MenuItem/<int:id>/',gByIDPuPatDel_MenuItem.as_view(),name='gByIDPuPatDel_MenuItem'),

    # RestaurantLike
    path('getPostRestaurantLike/',getPostRestaurantLike.as_view(),name='getPostRestaurantLike'),
    path('gByIDPuPatDel_RestaurantLike/<int:id>/',gByIDPuPatDel_RestaurantLike.as_view(),name='gByIDPuPatDel_RestaurantLike'),

    # MenuItemLike
    path('getPostMenuItemLike/', getPostMenuItemLike.as_view(),name='getPostMenuItemLike'),
    path('gByIDPuPatDel_MenuItemLike/<int:id>/', gByIDPuPatDel_MenuItemLike.as_view(),name='gByIDPuPatDel_MenuItemLike'),

    # MenuItemSave
    path('getPostMenuItemSave/', getPostMenuItemSave.as_view(), name='getPostMenuItemSave'),
    path('gByIDPuPatDel_MenuItemSave/<int:id>/',gByIDPuPatDel_MenuItemSave.as_view(),name='gByIDPuPatDel_MenuItemSave'),

    # Restaurant Session URLs
    path('recentlyViewedRestaurant/<int:id>/',RecentlyViewedRestaurantView.as_view(),name='recentlyViewedRestaurant'), #session post method use
    path('recentlyViewedRestaurant/',RecentlyViewedRestaurantView.as_view(),name='recentlyViewedRestaurant'), #session get method use

    # Restaurant cookies URLS
    path('restaurantPreferenceCookie/',RestaurantPreferenceCookieView.as_view(),name='restaurantPreferenceCookie'),



]