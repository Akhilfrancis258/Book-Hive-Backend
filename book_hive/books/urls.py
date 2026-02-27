from django.urls import path

from . import views

urlpatterns = [

    path('books/',views.BookListCreateView.as_view()),
    path('books/<str:uuid>/',views.BookRetrieveUpdateDestroyView.as_view()),
    path('bookstypes/',views.BookTypeListCreateView.as_view()),
    path('bookstypes/<str:uuid>/',views.BookTypeRetrieveUpdateDestroy.as_view()),
    path('authors/',views.AuthorListCreateView.as_view()),
    path('authors/<str:uuid>',views.AUthorRetrieveUpdateDestroy.as_view())

]

