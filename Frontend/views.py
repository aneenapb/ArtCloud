from django.shortcuts import render, redirect
from Backend.models import Productdb, Categorydb
from Frontend.models import RegisterDB, ContactDB, CartDB, PaymentDB
from django.contrib import messages

# Create your views here.

def home_page(req):
    pro = Productdb.objects.all()
    cat = Categorydb.objects.all()
    return render(req, "home.html", {'pro': pro, 'cat': cat})
def product_page(req, catname):
    pro = Productdb.objects.filter(CategoryName=catname)
    cat = Categorydb.objects.all()
    return render(req, "product.html", {'pro': pro, 'cat': cat})
def singleproduct_page(req, proid):
    pro = Productdb.objects.get(id=proid)
    cat = Categorydb.objects.all()
    return render(req, "singleproduct.html", {'pro': pro, 'cat': cat})
def userloginpage(req):
    pro = Productdb.objects.all()
    cat = Categorydb.objects.all()
    return render(req, "userlogin.html", {'pro': pro, 'cat': cat})
def save_userlogin_page(req):
    if req.method == "POST":
        a = req.POST.get('name')
        b = req.POST.get('email')
        c = req.POST.get('pass')
        obj = RegisterDB(UserName=a, Email=b, Password=c)
        obj.save()
        return redirect(userloginpage)
def UserLogin(request):
    if request.method == "POST":
        x = request.POST.get('username')
        y = request.POST.get('pass')
        if RegisterDB.objects.filter(UserName=x, Password=y).exists():
            messages.success(request, "Welcome")
            request.session['UserName'] = x
            request.session['Password'] = y
            return redirect(home_page)
        else:
            messages.error(request, "Invalid username or password")
            return redirect(userloginpage)
    else:
        messages.error(request, "Invalid username or password")
        return redirect(userloginpage)
def UserLogout(request):
    del request.session['UserName']
    del request.session['Password']
    messages.success(request, "Logout Successfully")
    return redirect(userloginpage)

#************************************************************************************************************

def contact_page(req):
    pro = Productdb.objects.all()
    cat = Categorydb.objects.all()
    return render(req, "contact.html", {'pro': pro, 'cat': cat})
def save_contact(req):
    if req.method == "POST":
        a = req.POST.get('coname')
        b = req.POST.get('coemail')
        c = req.POST.get('cosub')
        d = req.POST.get('comsg')
        obj = ContactDB(ContactName=a, ContactEmail=b, ContactSubject=c, ContactMessage=d)
        obj.save()
        messages.success(req, "Send successfully")
        return redirect(contact_page)
def about_page(req):
    pro = Productdb.objects.all()
    cat = Categorydb.objects.all()
    return render(req, "about.html", {'pro': pro, 'cat': cat})
def save_cart(request):
    if request.method == "POST":
        a = request.POST.get('uname')
        b = request.POST.get('pname')
        c = request.POST.get('qua')
        d = request.POST.get('pri')
        e = request.POST.get('sz')
        f = request.POST.get('totalpri')
        obj = CartDB(User_Name=a, Product_Name=b, Quantity=c, Price=d, Size=e, TotalPrice=f)
        obj.save()
        messages.success(request, "Saved cart successfully")
        return redirect(home_page)

def cart_page(request):
    pro = Productdb.objects.all()
    cat = Categorydb.objects.all()
    data = CartDB.objects.filter(User_Name=request.session['UserName'])
    x = 0
    for i in data:
        x = x+i.TotalPrice
    return render(request, "cart.html", {'pro': pro, 'cat': cat, 'data':data, 'x':x})
def delete_cart(request, d_id):
    data = CartDB.objects.filter(id=d_id)
    data.delete()
    messages.success(request, "Deleted successfully")
    return redirect(cart_page)
def payment_page(req,d_id):
    pro = Productdb.objects.all()
    cat = Categorydb.objects.all()
    data = CartDB.objects.get(id=d_id)
    return render(req, "payment.html", {'pro': pro, 'cat': cat, 'data': data})
def save_payment(request):
    if request.method == "POST":
        a = request.POST.get('uname')
        b = request.POST.get('pname')
        c = request.POST.get('sz')
        d = request.POST.get('totalpri')
        e = request.POST.get('cardno')
        f = request.POST.get('cardname')
        g = request.POST.get('add')
        h = request.POST.get('mob')
        i = request.POST.get('cvc')
        j = request.POST.get('date')
        obj = PaymentDB(User_Name=a, Product_Name=b, Size=c, TotalPrice=d, Card_Number=e, Cardholders_Name=f, Billing_Address=g, Mobile=h, Cvc=i, Expiration_Date=j)
        obj.save()
        messages.success(request, "Payment successfully")
        return redirect(home_page)

