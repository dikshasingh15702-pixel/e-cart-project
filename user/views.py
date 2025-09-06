from django.shortcuts import render, redirect
from django.http import HttpResponse
from.models import *
from django.db import connection
from datetime import datetime
from django.db.models import Q
# Create your views here.
def index (request) : 
    search=request.POST.get("search")    
    data=tblcategory.objects.all().order_by("-id")[0:40]
    pdata=""
    if search:
        pdata=tblproduct.objects.all().filter(Q(title__icontains=search) | Q(weight__icontains=search) | Q(discounted_price__icontains=search))
    else:
        pdata=tblproduct.objects.all().order_by("-id")[0:24]
    d={"cat":data,"products":pdata}   
    return render(request,"index.html",d)
def about(request) :
    return render(request,"about.html")
def team(request) :
    return render(request,"team.html")
def gallery(request) :
    data=tblgallery.objects.all()
    d={"gal":data}
    return render(request,"gallery.html",d)
def category(request) :
    return render(request,"category.html")
def services(request) :
    return render(request,"services.html")
def product(request):
    search=request.POST.get("search")
    cid=request.GET.get("x")
    cdata=tblcategory.objects.all().order_by("-id")
    pdata=""
    if cid:
       pdata=tblproduct.objects.all().filter(product_category=cid)
    elif search:
       pdata=tblproduct.objects.all().filter(Q(title__icontains=search) | Q(weight__icontains=search) | Q(discounted_price__icontains=search))
    else:
       pdata=tblproduct.objects.all().order_by("-id")
    d={"categories":cdata,"products":pdata}
    
    return render(request,"product.html",d)
def login(request):
    if request.method=="POST":
        email=request.POST.get("email") 
        password=request.POST.get("passwd")
        x=tblregister.objects.all().filter(email=email,password=password)
        if x.count()==1:
            request.session["name"]=str(x[0].name)
            request.session["userpic"]=str(x[0].picture)
            request.session["email"]=email
            cartItems=tblcart.objects.all().filter(userid=email).count()
            request.session["cartitems"]=cartItems            
            return HttpResponse("<script>alert('You are Login Successfully..'); location.href='/index/'</script>")
        else:
            return HttpResponse("<script>alert('Your Email Id or Password is Incorrect..');location.href='/login/'</script>")
    return render(request,"login.html")

def details(request):
    return render(request,"details.html")
def profile(request):
    email=request.session.get("email")
    if request.method=="POST":
        name=request.POST.get("uname")
        mobile=request.POST.get("umob")
        address=request.POST.get("uaddress")
        pincode=request.POST.get("upin")
        landmark=request.POST.get("umark")
        password=request.POST.get("upass")
        filename=request.FILES.get("upic")
        user=tblregister.objects.get(email=email)
        user.name=name     
        user.mobile=mobile  
        user.password=password 
        user.pincode=pincode 
        user.landmark=landmark 
        user.address=address 
        user.picture=filename
        user.save()
        request.session["name"]=str(name)
        return HttpResponse("<script>alert('Your profile is update successfully..');location.href='/profile/'</script>")
    data=tblregister.objects.all().filter(email=email)
    d={"data":data}
    return render(request,"profile.html",d)
def register(request):
    if request.method=="POST":
        name=request.POST.get("uname")
        email=request.POST.get("uemail")
        mobile=request.POST.get("umob")
        address=request.POST.get("uaddress")
        pincode=request.POST.get("upin")
        landmark=request.POST.get("umark")
        password=request.POST.get("upass")
        filename=request.FILES.get("upic")
        x=tblregister.objects.all().filter(email=email).count()
        if x==1:
            return HttpResponse("<script>alert('you are already Registered..');location.href='/register/'</>")
        else:
           tblregister(name=name,email=email,mobile=mobile,address=address,pincode=pincode,landmark=landmark,password=password,picture=filename,regdate=datetime.now().date()).save()
           return HttpResponse("<script>alert('your data registered Successfully..');location.href='/index/'</script>")
    
    
    return render(request,"register.html")
def cart(request):
    cartid=request.GET.get("cid")
    userid=request.session.get("email")
    d={}
    if userid:
     if cartid:
       tblcart.objects.all().filter(userid=userid,id=cartid).delete()
       a=tblcart.objects.all().filter(userid=userid).count()
       request.session["cartitems"]=a
       return HttpResponse("<script>alert('Your Item is Deleted from cart..');location.href='/cart/'</script>")
    cdata=tblcart.objects.all().filter(userid=userid).order_by("-id")
    d={"cartdata":cdata}
    if request.method=="POST":
       qt=int(request.POST.get("qt"))
       pname=request.POST.get("pname")
       pid=request.POST.get("pid")
       pinfo=request.POST.get("pinfo")
       pprice=request.POST.get("pprice")
       pweight=request.POST.get("pweight")
       dprice=float(request.POST.get("dprice"))
       ppicture=request.POST.get("ppicture")
       totalprice=qt*dprice
       if qt==0:
        return HttpResponse("<script>alert('Please Increase Cart Items..');location.href='/product/'</>")
       else:
         tblcart(userid=userid,pid=pid,product_name=pname,product_picture=ppicture,product_info=pinfo,product_price=pprice,discounted_price=dprice,total_price=totalprice,product_weight=pweight,product_quantity=qt,added_date=datetime.now().date()).save()
         cartItems=tblcart.objects.all().filter(userid=userid).count()
         request.session["cartitems"]=cartItems
         return HttpResponse("<script> alert('Your item is added in cart..');location.href='/product/'</script>")
          
    return render(request,"cart.html",d)
def orders(request):
    userid=request.session.get("email")
    if userid:
       cursor=connection.cursor()
       cursor.execute("insert into user_tblorder(userid,pid,product_name,product_picture,product_info,product_price,discounted_price,total_price,product_weight,product_quantity,added_date,status) select '"+str(userid)+"',pid,product_name,product_picture,product_info,product_price,discounted_price,total_price,product_weight,product_quantity, '"+str(datetime.now().date())+"' ,'Pending' from  user_tblcart where userid='"+str(userid)+"' ")
       tblcart.objects.all().filter(userid=userid).delete()
       a=tblcart.objects.all().filter(userid=userid).count()
       request.session["cartitems"]=a
       return HttpResponse("<script>alert(' Your order has been placed successfully..');location.href='/myorders/'</script>")
    return render(request,"orders.html")
def contact(request):
    if request.method=="POST":
        Name=request.POST.get("name")
        Mobile=request.POST.get("mob")
        Email=request.POST.get("email")
        Message=request.POST.get("msg")
        #d={"a":Name,"b":Mobile,"c":Email,}
        tblcontact(name=Name,mobile=Mobile,email=Email,message=Message).save()
        return HttpResponse("<script>alert('Data Saved Successfully');location.href='/index/'</>")

    return render(request,"contact.html")

def dashboard (request ) :
    return render  (request,"dashboard.html")
def logout (request) :
    user=request.session.get("email")
    if user :
        del request.session["email"]
        del request.session["name"]
        del request.session["userpic"]
        del request.session["cartitems"]
        return redirect("/login/")
        
    return render (request,"logout.html")

def myorders(request):
  userid=request.session.get("email")
  oid=request.GET.get("oid")
  if userid:
    pdata=tblorder.objects.all().filter(userid=userid,status="Pending").order_by("-id")
    sdata=tblorder.objects.all().filter(userid=userid,status="Success").order_by("-id")
    ddata=tblorder.objects.all().filter(userid=userid,status="Delivered").order_by("-id")
    if oid:
      tblorder.objects.all().filter(userid=userid,id=oid).delete()
      return HttpResponse("<script>alert('Your Order is Canceled Successfully');location.href='/myorders/'</script>")
    d={"pending":pdata,"success":sdata,"delivered":ddata}
  return render(request,"myorders.html",d)