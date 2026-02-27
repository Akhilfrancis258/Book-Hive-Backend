from django.shortcuts import render

from django.contrib.auth import authenticate

from rest_framework_simplejwt. tokens import RefreshToken

from rest_framework.views import APIView

from rest_framework.response import Response

# Create your views here.

class LoginAPIView(APIView):

    def post(self,request,*args,**kwargs):

        username = request.data.get('username')

        password = request.data.get('password')

        user = authenticate(username=username,password=password)

        if user:

            refresh_token = RefreshToken.for_user(user)

            access_token = refresh_token.access_token

            print(str(refresh_token))

            print(str(access_token))

            data = {'access_token':str(access_token),'refresh_token':str(refresh_token),'role':user.role}

            return Response(data)
        
        return Response({'msg':'invalid credintials'})