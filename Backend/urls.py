from django.urls import path
from Backend import views

urlpatterns = [
    path('index_page/', views.index_page, name="index_page"),
    path('adminlogin_page/', views.adminlogin_page, name="adminlogin_page"),
    path('Adminlogin/', views.Adminlogin, name="Adminlogin"),
    path('AdminLogout/', views.AdminLogout, name="AdminLogout"),


    path('category_page/', views.category_page, name="category_page"),
    path('save_category/', views.save_category, name="save_category"),
    path('display_category/', views.display_category, name="display_category"),
    path('edit_category/<int:c_id>/', views.edit_category, name="edit_category"),
    path('update_category/<int:c_id>/', views.update_category, name="update_category"),
    path('delete_category/<int:c_id>/', views.delete_category, name="delete_category"),
    path('product_page/', views.product_page, name="product_page"),
    path('save_product/', views.save_product, name="save_product"),
    path('display_product/', views.display_product, name="display_product"),
    path('edit_product/<int:p_id>/', views.edit_product, name="edit_product"),
    path('update_product/<int:p_id>/', views.update_product, name="update_product"),
    path('delete_product/<int:p_id>/', views.delete_product, name="delete_product"),


    path('display_login/', views.display_login, name="display_login"),
    path('delete_login/<int:log_id>/', views.delete_login, name="delete_login"),
    path('display_contact/', views.display_contact, name="display_contact"),
    path('delete_contact/<int:con_id>/', views.delete_contact, name="delete_contact"),
    path('display_payment/', views.display_payment, name="display_payment"),
    path('delete_payment/<int:pay_id>/', views.delete_payment, name="delete_payment"),
]