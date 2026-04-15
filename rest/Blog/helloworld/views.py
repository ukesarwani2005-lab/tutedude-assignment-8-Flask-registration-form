from django.shortcuts import render
from rest_framework.response import Response
from rest_framework.decorators import APIView
from helloworld.serializes import PostSerializer
from rest_framework.viewsets import ModelViewSet
from helloworld.models import post
from rest_framework.permissions import IsAuthenticated
from helloworld.permissions import IsPostPossessor
from rest_framework import filters
from helloworld.filters import Postfilter
from django_filters.rest_framework import DjangoFilterBackend
# Create your views here.
class HelloWorldView(APIView):
    def get(self,request):
        return Response({'message':'Hello World'})
    
class Postview(ModelViewSet):
    permission_classes=[IsAuthenticated,IsPostPossessor]
    serializer_class=PostSerializer
    filter_backends=[DjangoFilterBackend,filters.SearchFilter,filters.OrderingFilter]
    filter_class=Postfilter
    ordering_fields=['id']
    search_fields=['title','content']

    def get_queryset(self):
        return post.objects.filter(created_by=self.request.user)