from django.urls import path
from .views import categories_page, centers_by_category, center_detail, create_center, update_center, delete_center

urlpatterns = [
    path('', categories_page, name='categories_page'),
    path('category/<int:pk>/', centers_by_category, name='centers_by_category'),
    path('center/<int:pk>/', center_detail, name='center_detail'),
    path('create-center', create_center, name='create_center'),
    path('update-center/<int:pk>/', update_center, name='update_center'),
    path('delete-center/<int:pk>/', delete_center, name='delete_center'),
]
