from django.urls import path
from .views import UserAPIView, UserLoginAPIView, ProductView,ProductPurchaseAPIView,ProductListAPIView,UserLogoutAPIView
from .views import UserLoginAPIView, UserRegisterAPIView, login_page,register_page,product_page



urlpatterns = [
    path('users/', UserAPIView.as_view(), name='user_list'),
    path('users/<int:pk>/', UserAPIView.as_view(), name='user_detail'),
    # path('login1/', UserLoginAPIView.as_view(), name='user_login'),
    
    path('products/', ProductView.as_view(), name='product_api'),
    path('products/<int:pk>', ProductView.as_view(), name='product_api'),
    path('products/purchase/', ProductPurchaseAPIView.as_view(), name='product_purchase'),
    path('products/list/', ProductListAPIView.as_view(), name='product_list'),


    path('login/', login_page, name='login_page'),
    path('register/', register_page, name='register_page'),
    path('product/', product_page, name='product_page'),

    # API endpoints
    path('login1/', UserLoginAPIView.as_view(), name='api_login'),
    path('register1/', UserRegisterAPIView.as_view(), name='api_register'),
    path('logout1/', UserLogoutAPIView.as_view(), name='api_logout'),


]

'''
GET /api/users/ - UserAPIView.get() - List all users
POST /api/users/ - UserAPIView.post() - Create a new user
GET /api/users/<int:pk>/ - UserAPIView.get() - Retrieve a specific user
PUT /api/users/<int:pk>/ - UserAPIView.put() - Update a specific user
DELETE /api/users/<int:pk>/ - UserAPIView.delete() - Delete a specific user
POST /api/login/ - UserLoginAPIView.post() - User login

GET /api/products/ - ProductView.get() - List all products
POST /api/products/ - ProductView.post() - Create a new product
POST /api/products/purchase/ - ProductPurchaseAPIView.post() - Purchase a product

GET /api/products/list/ - ProductListAPIView.get() - List all products with filtering and sorting options
'''