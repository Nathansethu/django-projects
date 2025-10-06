from django.shortcuts import render, redirect, get_object_or_404
from .models import *
from django.contrib import messages
from .form import CustomUserForm
from django.contrib.auth import authenticate, login, logout
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods
import json

def home(request):
    Products = product.objects.filter(treanding=1)
    return render(request, "shop/index.html", {"Products": Products})

def fav_viewpage(request):
     if request.user.is_authenticated:
         fav=Fav.objects.filter(User=request.user)
         return render(request,"shop/fav.html",{"fav":fav})
     else:
         return redirect("/")
     
def cart_page(request):
     if request.user.is_authenticated:
         cart=Cart.objects.filter(User=request.user)
         return render(request,"shop/cart.html",{"cart":cart})
     else:
         return redirect("/")     
     


@csrf_exempt  # Add this decorator to handle CSRF for AJAX requests
def fav_view(request):
    if request.method == "POST" and request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        if request.user.is_authenticated:
                data = json.loads(request.body)
                product_id = data['pid']
                product_status = product.objects.get(id=product_id)
                if product_status:
                    if Fav.objects.filter( User=request.user.id, product_id=product_id): 
                        return JsonResponse({"status": "Product Already in favourite"}, status=200)
                    else:
                         Fav.objects.create( User=request.user, product_id=product_id)
                         return JsonResponse({"status": "Product Added to favourite"}, status=200)           
                
        else:
            return JsonResponse({"error": "Please login to add items to favourite"}, status=401)
    else:
        return JsonResponse({"error": "Invalid request method"}, status=405)
        

@csrf_exempt  # Add this decorator to handle CSRF for AJAX requests
def add_to_cart(request):
    if request.method == "POST" and request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        if request.user.is_authenticated:
            try:
                data = json.loads(request.body)
                
                # Get and validate data
                product_qty = int(data['Product_qty'])  # Convert to int and validate
                product_id = data['pid']
                
                # Validate inputs
                if product_qty <= 0:
                    return JsonResponse({"error": "Quantity must be greater than 0"}, status=400)
                
                # Check if product exists
                try:
                    product_status = product.objects.get(id=product_id)
                except product.DoesNotExist:
                    return JsonResponse({"error": "Product not found"}, status=404)
                
                # Check if product is available
                if product_status.quantity < product_qty:
                    return JsonResponse({"error": "Insufficient stock available"}, status=400)
                
                # Check if product already exists in user's cart
                # Fixed: Use 'product' instead of 'product_id'
                existing_cart_item = Cart.objects.filter(User=request.user, product=product_status).first()
                
                if existing_cart_item:
                    # Update quantity if item already exists
                    new_quantity = existing_cart_item.product_qty + product_qty
                    if product_status.quantity < new_quantity:
                        return JsonResponse({"error": "Cannot add more items. Insufficient stock"}, status=400)
                    
                    existing_cart_item.product_qty = new_quantity
                    existing_cart_item.save()
                    return JsonResponse({"message": "Cart updated successfully"}, status=200)
                else:
                    # Create new cart item
                    # Fixed: Use 'product=product_status' instead of 'product_id=product_id'
                    Cart.objects.create(
                        User=request.user,
                        product=product_status,  # Pass the product object, not ID
                        product_qty=product_qty
                    )
                    return JsonResponse({"message": "Product added to cart successfully"}, status=200)
                
            except ValueError:
                return JsonResponse({"error": "Invalid quantity format"}, status=400)
            except KeyError as e:
                return JsonResponse({"error": f"Missing required field: {str(e)}"}, status=400)
            except json.JSONDecodeError:
                return JsonResponse({"error": "Invalid JSON data"}, status=400)
            except Exception as e:
                print(f"Error in add_to_cart: {str(e)}")
                return JsonResponse({"error": "An error occurred while adding to cart"}, status=500)
        else:
            return JsonResponse({"error": "Please login to add items to cart"}, status=401)
    else:
        return JsonResponse({"error": "Invalid request method"}, status=405)
    
@csrf_exempt
def remove_cart(request,cid):
    cartitem=Cart.objects.get(id=cid)
    cartitem.delete()
    return redirect("/cart")

@csrf_exempt
def remove_fav(request,fid):
    favitem=Fav.objects.get(id=fid)
    favitem.delete()
    return redirect("/favpage")




def logout_view(request):
    if request.user.is_authenticated:
        logout(request)
    return redirect('login')
    
def login_view(request):
    if request.user.is_authenticated:
        return redirect('/')
    else:
        if request.method == 'POST':
             username = request.POST.get('username')
             password = request.POST.get('password')
             user = authenticate(request, username=username, password=password)
             if user is not None:
                 login(request, user)
                 messages.success(request, "Login successful!")
                 return redirect('home')
             else:
                 messages.error(request, "Invalid username or password.")
                 return redirect("/login")
        return render(request, 'shop/login.html')
             
  
    
def reg(request):
    if request.method == 'POST':
        form = CustomUserForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Registration Success! You can login now.')
            return redirect('/')
    else:
        form = CustomUserForm()  

    return render(request, "shop/register.html", {'form': form})

def collections(request):
    catagories=catagory.objects.filter(status=0)
    return render(request, "shop/collections.html",{"catagories":catagories})

def collectionsview(request,name):
    if(catagory.objects.filter(name=name,status=0)):
        Products = product.objects.filter(catagory__name=name)
        return render(request, "shop/products/index.html",{"Products":Products,"catagory_name":name})
    else:
        messages.warning(request,"No such Catagory Found")
        return redirect('collections')
    
def product_details(request, cname, pname):
    if(catagory.objects.filter(name=cname, status=0)):
        if(product.objects.filter(name=pname, status=0)):
            Products = product.objects.filter(name=pname, status=0).first()
            return render(request, "shop/products/product_details.html", {"Products": Products})
        else:
            messages.warning(request, "No such Product Found")
            return redirect('collection')
    else:
        messages.warning(request, "No such Category Found")
        return redirect('collection')  
    
def pay(request):
     return render(request, "shop/payment.html")   
    
