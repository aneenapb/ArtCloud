from django.urls import path
from Frontend import views

urlpatterns = [
    path('home_page/', views.home_page, name="home_page"),
    path('product_page/<catname>/', views.product_page, name="product_page"),
    path('singleproduct_page/<int:proid>/', views.singleproduct_page, name="singleproduct_page"),


    path('userloginpage/', views.userloginpage, name="userloginpage"),
    path('save_userlogin_page/', views.save_userlogin_page, name="save_userlogin_page"),
    path('UserLogin/', views.UserLogin, name="UserLogin"),
    path('UserLogout/', views.UserLogout, name="UserLogout"),


    path('contact_page/', views.contact_page, name="contact_page"),
    path('save_contact/', views.save_contact, name="save_contact"),
    path('about_page/', views.about_page, name="about_page"),
    path('save_cart/', views.save_cart, name="save_cart"),
    path('cart_page/', views.cart_page, name="cart_page"),
    path('delete_cart/<int:d_id>/', views.delete_cart, name="delete_cart"),
    path('payment_page/<int:d_id>/', views.payment_page, name="payment_page"),
    path('save_payment/', views.save_payment, name="save_payment"),


]