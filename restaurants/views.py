from django.shortcuts import render
from rest_framework.response import Response
from rest_framework.decorators import APIView
from restaurants.models import*
from restaurants.serializers import*
from rest_framework import serializers
from rest_framework import status
from rest_framework.permissions import IsAuthenticated

# Caches packeges 
from django.views.decorators.cache import cache_page
from django.utils.decorators import method_decorator

# Create your views here.

permission_classes = [IsAuthenticated]

# Restaurant
@method_decorator(cache_page(60 * 5), name='dispatch') #cache implement
class getPostRestaurant(APIView):

    def get(self,reqeust):
        print("Restaurant API view executed")

        restaurant=Restaurant.objects.all()
        ser=RestaurantSerializer(restaurant,many=True)
        return Response({'data':ser.data}, status=status.HTTP_200_OK)

@method_decorator(cache_page(60 * 5), name='dispatch') #cache implement
class gByIDPuPatDel_Restaurant(APIView):

    def get(self,request,id):
        try:
            restaurant=Restaurant.objects.get(pk=id)
            ser=RestaurantSerializer(restaurant)
            return Response({'data':ser.data},status=status.HTTP_200_OK)
        except:
            return Response({'errors':ser.errors},status=status.HTTP_404_NOT_FOUND)

# MenuItem class API------------------------------------------------------------------------------------------
@method_decorator(cache_page(60 * 5), name='dispatch') #cache implement
class getPostMenuItem(APIView):

    def get(self,request):
        menuItem=MenuItem.objects.all()
        ser=MenuItemSerializer(menuItem,many=True)
        return Response({'data':ser.data},status=status.HTTP_200_OK)

@method_decorator(cache_page(60 * 5), name='dispatch') #cache implement
class gByIDPuPatDel_MenuItem(APIView):

    def get(self,request,id):
        try:
            menuitem=MenuItem.objects.get(pk=id)
            ser=MenuItemSerializer(menuitem)
            return Response({'data':ser.data},status=status.HTTP_200_OK)
        except:
            return Response({'errors':ser.errors},status=status.HTTP_404_NOT_FOUND)


# RestaurantLike -----------------------------------------------------------------------------------------------
class getPostRestaurantLike(APIView):

    permission_classes = [IsAuthenticated]

    def get(self,request):
        try:
            # restaurantLike=RestaurantLike.objects.all()
            restaurantLike = RestaurantLike.objects.filter(user=request.user)
            ser=RestaurantLikeSerializer(restaurantLike,many=True)
            return Response({'data':ser.data},status=status.HTTP_200_OK)
        except:
            return Response({'errors':ser.errors},status=status.HTTP_404_NOT_FOUND)

    def post(self,request):
        ser=RestaurantLikeSerializer(data=request.data)
        if ser.is_valid():
            ser.save(user=request.user)
            return Response({'data':ser.data},status=status.HTTP_201_CREATED)
        else:
            return Response({'errors':ser.errors},status=status.HTTP_400_BAD_REQUEST)

        
class gByIDPuPatDel_RestaurantLike(APIView):

    permission_classes = [IsAuthenticated]

    def get(self,request,id):
        try:
            restaurantLike=RestaurantLike.objects.get(pk=id)
            ser=RestaurantLikeSerializer(restaurantLike)
            return Response({'data':ser.data},status=status.HTTP_200_OK)
        except:
            return Response({'errors':ser.errors},status=status.HTTP_404_NOT_FOUND)


    def delete(self,reqeust,id):
        try:
            restaurantLike=RestaurantLike.objects.get(pk=id)
            restaurantLike.delete()
            return Response({'msg':'RestaurantLike Deleted Successfully..'},status=status.HTTP_200_OK)
        except:
            return Response({'msg':'Something is went Wrong..'},status=status.HTTP_404_NOT_FOUND)

# MenuItemLike -----------------------------------------------------------------------------------------------------
class getPostMenuItemLike(APIView):

    permission_classes =[IsAuthenticated]

    def get(self,request):
        try:
            # menuItemLike = MenuItemLike.objects.all()
            menuItemLike = MenuItemLike.objects.filter(user=request.user)
            ser=MenuItemLikeSerializer(menuItemLike,many=True)
            return Response({'data':ser.data},status=status.HTTP_200_OK)
        except:
            return Response({'errors':ser.errors},status=status.HTTP_404_NOT_FOUND)

    def post(self,request):
        ser=MenuItemLikeSerializer(data=request.data)
        if ser.is_valid():
            ser.save(user=request.user)
            return Response({'data':ser.data},status=status.HTTP_201_CREATED)
        else:
            return Response({'errors':ser.errors},status=status.HTTP_400_BAD_REQUEST)

class gByIDPuPatDel_MenuItemLike(APIView):

    permission_classes = [IsAuthenticated]

    def get(self,reqeust,id):
        try:
            menuItemLike=MenuItemLike.objects.get(pk=id)
            ser=MenuItemLikeSerializer(menuItemLike)
            return Response({'data':ser.data},status=status.HTTP_200_OK)
        except:
            return Response({'errors':ser.errors},status=status.HTTP_404_NOT_FOUND)

    def delete(self,request,id):
        try:
            menuItemLike=MenuItemLike.objects.get(pk=id)
            menuItemLike.delete()
            return Response({'msg':'MenuItemLike Deleted Successfully..'},status=status.HTTP_200_OK)
        except:
            return Response({'msg':'Something went wrong..'},status=status.HTTP_404_NOT_FOUND)

# MenuItemSave -------------------------------------------------------------------------------------------------------
class getPostMenuItemSave(APIView):

    permission_classes = [IsAuthenticated]

    def get(self,request):
        try:
            # menuItemSave=MenuItemSave.objects.all()
            menuItemSave = MenuItemSave.objects.filter(user=request.user)
            ser=MenuItemSaveSerializer(menuItemSave,many=True)
            return Response({'data':ser.data},status=status.HTTP_200_OK)
        except:
            return Response({'errors':ser.errors},status=status.HTTP_404_NOT_FOUND)

    def post(self,request):
        ser=MenuItemSaveSerializer(data=request.data)
        if ser.is_valid():
            ser.save(user=request.user)
            return Response({'data':ser.data},status=status.HTTP_201_CREATED)
        else:
            return Response({'errors':ser.errors},status=status.HTTP_400_BAD_REQUEST)

class gByIDPuPatDel_MenuItemSave(APIView):

    permission_classes = [IsAuthenticated]

    def get(self,requesr,id):
        try:
            menuItemSave=MenuItemSave.objects.get(pk=id)
            ser=MenuItemSaveSerializer(menuItemSave)
            return Response({'data':ser.data},status=status.HTTP_200_OK)
        except:
            return Response({'errors':ser.errors}, status=status.HTTP_404_NOT_FOUND)


    def delete(self,request,id):
        try:
            menuItemSave=MenuItemSave.objects.get(pk=id)
            menuItemSave.delete()
            return Response({'msg':'MenuItemSave Deleted Successfully..'},status=status.HTTP_200_OK)
        except:
            return Response({'msg':'Something is went wrong..'},status=status.HTTP_404_NOT_FOUND)

        
# Restaurant session view-------------------------------------------------------------------------------------------------
class RecentlyViewedRestaurantView(APIView):

    # post method api
    def post(self, request, id):
        try:
            restaurant = Restaurant.objects.get(pk=id)

            recently_viewed = request.session.get('recently_viewed_restaurants', [])

            if id in recently_viewed:
                recently_viewed.remove(id)

            recently_viewed.insert(0, id)

            request.session['recently_viewed_restaurants'] = recently_viewed[:5]

            return Response({'message': 'Restaurant added to recently viewed.','recently_viewed': recently_viewed[:5]}, status=status.HTTP_200_OK)

        except Restaurant.DoesNotExist:
            return Response({'error': 'Restaurant not found.'},status=status.HTTP_404_NOT_FOUND)

    # get method api
    def get(self, request):
        recently_viewed = request.session.get('recently_viewed_restaurants', [])

        restaurants = Restaurant.objects.filter(id__in=recently_viewed)

        ser = RestaurantSerializer(restaurants, many=True)

        return Response({'recently_viewed_restaurants': ser.data}, status=status.HTTP_200_OK)

# Restaurant Cookies class ---------------------------------------------------------------------------------------
class RestaurantPreferenceCookieView(APIView):

    #post method api
    def post(self, request):
        category = request.data.get('category')

        if not category:
            return Response({'error': 'Category is required.'},status=status.HTTP_400_BAD_REQUEST)

        response = Response({'message': 'Restaurant preference saved successfully.','category': category}, status=status.HTTP_200_OK)

        response.set_cookie(key='preferred_restaurant_category',value=category,max_age=60 * 60 * 24 * 30,httponly=True,samesite='Lax')

        return response

    #get method api
    def get(self, request):
        category = request.COOKIES.get('preferred_restaurant_category')

        return Response({'preferred_category': category}, status=status.HTTP_200_OK)



    

        

               
        

        
            