from django.shortcuts import render
from rest_framework.response import Response
from rest_framework.decorators import APIView
from restaurants.models import*
from restaurants.serializers import*
from rest_framework import serializers
from rest_framework import status
from rest_framework.permissions import IsAuthenticated

# Create your views here.

permission_classes = [IsAuthenticated]

# Restaurant
class getPostRestaurant(APIView):

    def get(self,reqeust):
        restaurant=Restaurant.objects.all()
        ser=RestaurantSerializer(restaurant,many=True)
        return Response({'data':ser.data}, status=status.HTTP_200_OK)

class gByIDPuPatDel_Restaurant(APIView):

    def get(self,request,id):
        try:
            restaurant=Restaurant.objects.get(pk=id)
            ser=RestaurantSerializer(restaurant)
            return Response({'data':ser.data},status=status.HTTP_200_OK)
        except:
            return Response({'errors':ser.errors},status=status.HTTP_404_NOT_FOUND)

# MenuItem class API------------------------------------------------------------------------------------------
class getPostMenuItem(APIView):

    def get(self,request):
        menuItem=MenuItem.objects.all()
        ser=MenuItemSerializer(menuItem,many=True)
        return Response({'data':ser.data},status=status.HTTP_200_OK)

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

        





    

        

               
        

        
            