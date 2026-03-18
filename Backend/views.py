from django.shortcuts import render, redirect
from Backend.models import Categorydb, Productdb
from Frontend.models import RegisterDB, ContactDB, PaymentDB
from django.core.files.storage import FileSystemStorage
from django.utils.datastructures import MultiValueDictKeyError
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login
from django.contrib import messages

# Create your views here.
def index_page(req):
    return render(req, "index.html")

#************************************************************************************

def adminlogin_page(request):
    pro = Productdb.objects.all()
    cat = Categorydb.objects.all()
    return render(request, "adminlogin.html", {'pro': pro, 'cat': cat})
def Adminlogin(request):
    if request.method == "POST":
        a = request.POST.get('uname')
        b = request.POST.get('pass')
        if User.objects.filter(username__contains=a).exists():
            c = authenticate(username=a, password=b)
            if c is not None:
                login(request, c)
                messages.success(request, "Welcome")
                request.session['username'] = a
                request.session['password'] = b
                return redirect(index_page)
            else:
                messages.error(request, "Invalid username or password")
                return redirect(adminlogin_page)
        else:
            messages.error(request, "Invalid username or password")
            return redirect(adminlogin_page)
def AdminLogout(request):
    del request.session['username']
    del request.session['password']
    messages.success(request, "Logout successfully")
    return redirect(adminlogin_page)

#***********************************************************************************

def category_page(req):
    return render(req, "addcategory.html")
def save_category(req):
    if req.method == "POST":
        a = req.POST.get('name')
        b = req.POST.get('desc')
        c = req.FILES['image']
        obj = Categorydb(CategoryName=a, Description=b, Image=c)
        obj.save()
        messages.success(req, "Category saved successfully")
        return redirect(category_page)
def display_category(req):
    cat = Categorydb.objects.all()
    return render(req, "displaycategory.html", {'cat': cat})
def edit_category(req, c_id):
    cat = Categorydb.objects.get(id=c_id)
    return render(req, "editcategory.html", {'cat': cat})
def update_category(req, c_id):
    if req.method == "POST":
        a = req.POST.get('name')
        b = req.POST.get('desc')
        try:
            c = req.FILES['image']
            fs = FileSystemStorage()
            file = fs.save(c.name, c)
        except MultiValueDictKeyError:
            file = Categorydb.objects.get(id=c_id).Image
        Categorydb.objects.filter(id=c_id).update(CategoryName=a, Description=b, Image=file)
        messages.success(req, "Updated successfully")
        return redirect(display_category)
def delete_category(req, c_id):
    data = Categorydb.objects.filter(id=c_id)
    data.delete()
    messages.success(req, "Deleted successfully")
    return redirect(display_category)

#******************************************************************************************************

def product_page(req):
    cat = Categorydb.objects.all()
    return render(req, "Addproduct.html", {'cat': cat})
def save_product(req):
    if req.method == "POST":
        a = req.POST.get('name')
        b = req.POST.get('pname')
        c = req.POST.get('price')
        d = req.POST.get('desc')
        e = req.FILES['image']
        obj = Productdb(CategoryName=a, ProductName=b, Price=c, Description=d, Image=e)
        obj.save()
        messages.success(req, "Product saved successfully")
        return redirect(product_page)
def display_product(req):
    pro = Productdb.objects.all()
    return render(req, "displayproduct.html", {'pro': pro})
def edit_product(req, p_id):
    pro = Productdb.objects.get(id=p_id)
    return render(req, "Editproduct.html", {'pro': pro})
def update_product(req, p_id):
    if req.method == "POST":
        a = req.POST.get('name')
        b = req.POST.get('pname')
        c = req.POST.get('price')
        d = req.POST.get('desc')
        try:
            e = req.FILES['image']
            fs = FileSystemStorage()
            file = fs.save(e.name, e)
        except MultiValueDictKeyError:
            file = Productdb.objects.get(id=p_id).Image
        Productdb.objects.filter(id=p_id).update(CategoryName=a, ProductName=b, Price=c, Description=d, Image=file)
        messages.success(req, "Updated successfully")
        return redirect(display_product)
def delete_product(req, p_id):
    data = Productdb.objects.filter(id=p_id)
    data.delete()
    messages.success(req, "Deleted successfully")
    return redirect(display_product)

#**********************************************************************************************************

def display_login(req):
    log = RegisterDB.objects.all()
    return render(req, "displaylogin.html", {'log': log})
def delete_login(req, log_id):
    data = RegisterDB.objects.filter(id=log_id)
    data.delete()
    messages.success(req, "Deleted successfully")
    return redirect(display_login)
def display_contact(req):
    con = ContactDB.objects.all()
    return render(req, "displaycontact.html", {'con': con})
def delete_contact(req, con_id):
    data = ContactDB.objects.filter(id=con_id)
    data.delete()
    messages.success(req, "Deleted successfully")
    return redirect(display_contact)
def display_payment(req):
    pay = PaymentDB.objects.all()
    return render(req, "displaypayment.html", {'pay': pay})
def delete_payment(req, pay_id):
    data = PaymentDB.objects.filter(id=pay_id)
    data.delete()
    messages.success(req, "Deleted successfully")
    return redirect(display_payment)


