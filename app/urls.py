from django.urls import path
from .views import *

urlpatterns = [
    path('category/create-list', CategoryListCreateView.as_view()),
    path('category/update-delete/<int:pk>/', CategoryUpdateDelete.as_view()),

    path('lesson/list/create', LessonListCreateView.as_view()),
    path('lesson/update/delete/<int:pk>/', LessonUpdateDelete.as_view())


]
