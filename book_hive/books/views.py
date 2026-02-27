from django.shortcuts import render

from rest_framework.views import APIView

from rest_framework.response import Response

from .models import Book,BookType,Author

from .serializers import BookReadSerializer,BookWriteSerializer,BookTypeReadSerializer,BookTypeWriteSerializer,AuthorReadSerializer,AuthorWriteSerializer

from rest_framework.authentication import BasicAuthentication,SessionAuthentication,TokenAuthentication

from rest_framework.permissions import IsAdminUser,IsAuthenticated,IsAuthenticatedOrReadOnly,AllowAny

from authentications.permissions import IsAdmin,IsUser

from rest_framework_simplejwt.authentication import JWTAuthentication

from book_hive.pagination import CustomPagination

# Create your views here.

class BookListCreateView(APIView):

    read_serializer_class = BookReadSerializer

    write_serializer_class = BookWriteSerializer

    authentication_classes = [JWTAuthentication]

    pagination_class = CustomPagination

    def get_permissions(self):

        if self.request.method == 'POST':

            return [IsAdmin()]

        return super().get_permissions()

    def get(self,request,*args,**kwargs):

        books = Book.objects.filter(active_status=True)

        paginator = self.pagination_class()

        paginator_queryset = paginator.paginate_queryset(books,request)

        book_serializer = self.read_serializer_class(paginator_queryset,many=True)

        return paginator.get_paginated_response(book_serializer.data)
    
    def post(self,request,*args,**kwargs):

        book_serializer = self.write_serializer_class(data=request.data)

        if book_serializer.is_valid():

            book_serializer.save()

            data = {'msg':'book created successfully'}

            return Response(data)
        
        return Response(book_serializer.errors,status=400)
    
class BookRetrieveUpdateDestroyView(APIView):

    read_serializer_class = BookReadSerializer

    write_serializer_class = BookWriteSerializer

    authentication_classes = [JWTAuthentication]

    def get(self,request,*args,**kwargs):

        uuid = kwargs.get('uuid')

        book = Book.objects.get(uuid=uuid)

        book_serializer = self.read_serializer_class(book)

        return Response(book_serializer.data)
       
    def get_permissions(self):

        if self.request.method in ['PUT','DELETE'] :

            return [IsAdmin()]

        return super().get_permissions()
    
    def put(self,request,*args,**kwargs):

        uuid = kwargs.get('uuid')

        book = Book.objects.get(uuid=uuid)

        book_serializer = self.write_serializer_class(data=request.data,instance=book,partial=True)

        if book_serializer.is_valid():

            book_serializer.save()

            data = {'msg':'book updated successfully'}

            return Response(data)
        
        return Response(book_serializer.errors,status=400)
    
    def delete(self,request,*args,**kwargs):

        uuid = kwargs.get('uuid')

        book = Book.objects.get(uuid=uuid)

        book.active_status = False

        book.save()

        data = {'msg':'book delete successfully'}

        return Response(data)
    
class BookTypeListCreateView(APIView):

    read_serializer_class = BookTypeReadSerializer

    write_serializer_class = BookTypeWriteSerializer

    def get(self,request,*args,**kwargs):

        booktypes = BookType.objects.filter(active_status=True)

        booktype_serializers = self.read_serializer_class(booktypes,many=True)

        return Response(booktype_serializers.data)
    
    def post(self,request,*args,**kwargs):

        booktype_serializer = self.write_serializer_class(data=request.data)

        if booktype_serializer.is_valid():

            booktype_serializer.save()

            data = {'msg':'booktype created successfully'}

            return Response(data)
        
        return Response(booktype_serializer.error,status=400)
    
class BookTypeRetrieveUpdateDestroy(APIView):

    read_serializer_class = BookTypeReadSerializer

    write_serializer_class = BookTypeWriteSerializer

    def get(self,request,*args,**kwargs):

        uuid = kwargs.get('uuid')

        booktype = BookType.objects.get(uuid=uuid)

        booktype_serializer = self.read_serializer_class(booktype)

        return Response(booktype_serializer.data)
    
    def put(self,request,*args,**kwargs):

        uuid = kwargs.get('uuid')

        booktype = BookType.objects.get(uuid=uuid)

        booktype_serializer = self.read_serializer_class(data=request.data,instance=booktype,partial=True)

        if booktype_serializer.is_valid():

            booktype_serializer.save()

            data = {'msg':'booktype updated successfully'}

            return Response(data)
        
        return Response(booktype_serializer.errors,status=400)
    
    def delete(self,request,*args,**kwargs):

        uuid = kwargs.get('uuid')

        booktype = BookType.objects.get(uuid=uuid)

        booktype.active_status = False

        booktype.save()

        data = {'msg':'book delete successfully'}

        return Response(data)
    
class AuthorListCreateView(APIView):

    read_serializer_class = AuthorReadSerializer

    write_serializer_class = AuthorWriteSerializer
    
    def get(self,request,*args,**kwargs):

        authornames = Author.objects.filter(active_status=True)

        authername_serializers = self.read_serializer_class(authornames,many=True)

        return Response(authername_serializers.data)
    
    def post(self,request,*args,**kwargs):

        authorname_serializers = self.write_serializer_class(data=request.data)

        if authorname_serializers.is_valid():

            authorname_serializers.save()

            data = {'msg': 'author name created succesfully'}

            return Response(data)
        
        return Response(authorname_serializers.error(status=400))

class AUthorRetrieveUpdateDestroy(APIView):

    read_serializer_class = BookTypeReadSerializer

    write_serializer_class = BookTypeWriteSerializer

    def get(self,request,*args,**kwargs):

        uuid = kwargs.get('uuid')

        booktype = BookType.objects.get(uuid=uuid)

        booktype_serializer = self.read_serializer_class(booktype)

        return Response(booktype_serializer.data)
    
    def put(self,request,*args,**kwargs):

        uuid = kwargs.get('uuid')

        booktype = BookType.objects.get(uuid=uuid)

        booktype_serializer = self.read_serializer_class(data=request.data,instance=booktype,partial=True)

        if booktype_serializer.is_valid():

            booktype_serializer.save()

            data = {'msg':'booktype updated successfully'}

            return Response(data)
        
        return Response(booktype_serializer.errors,status=400)
    
    def delete(self,request,*args,**kwargs):

        uuid = kwargs.get('uuid')

        booktype = BookType.objects.get(uuid=uuid)

        booktype.active_status = False

        booktype.save()

        data = {'msg':'book delete successfully'}

        return Response(data)