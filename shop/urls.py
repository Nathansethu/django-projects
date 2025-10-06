from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name="home"),
    path('register', views.reg, name="register"),
    path('login', views.login_view, name="login"), 
    path('logout', views.logout_view, name='logout'),
    path('cart', views.cart_page, name='cart'),
    path('fav', views.fav_view, name='fav'),
    path('favpage', views.fav_viewpage, name='favpage'),
    path('remove_fav/<str:fid>', views.remove_fav, name='remove_fav'),
    path('remove_cart/<str:cid>', views.remove_cart, name='remove_cart'),
    path('collections', views.collections, name="collections"),
    path('collections/<str:name>', views.collectionsview, name="collections"),
    path('collections/<str:cname>/<str:pname>', views.product_details, name="product_details"),
    path('addtocart', views.add_to_cart, name='addtocart'),
    path('payment',views.pay,name='payment')
   
]