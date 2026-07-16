from django.shortcuts import render, redirect, get_object_or_404 
from django.contrib import messages
from .form import FoodForm, RegisterForm
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required 

# Create your views here.
from .models import Food, Cart, Order, OrderItem

def food_list(request):
    foods= Food.objects.all()

    query=request.GET.get('q') #Checks if the user searched something in the URL
    if query:
        foods= foods.filter(name__icontains=query)

    return render(request, 'food_list.html' ,{'foods':foods})
@login_required
def add_food(request):
    if request.user.is_authenticated:

        form= FoodForm(request.POST or None,request.FILES or None)

        if form.is_valid():
            form.save()
            return redirect ('food_list')
    
        return render(request,'add_food.html',{'form':form})
    else:
        return redirect('login_food')
@login_required
def edit_food(request,pk):
    food= get_object_or_404(Food, pk=pk)

    form=FoodForm(
        request.POST or None,
        request.FILES or None,
        instance=food
    )
    if form.is_valid():
        food.save()
        return redirect('food_list')
    return render(request,'add_food.html',{'form':form})
@login_required
def delete_food(request,pk):
    food=get_object_or_404(Food,pk=pk)
    if request.method=="POST":
        food.delete()
        messages.success(request,"The selected food list has been deleted")
        return redirect('food_list')
    return render (request,'delete_food.html',{'food':food})
@login_required
def cart(request):
    if request.user.is_authenticated:

        items= Cart.objects.filter(user=request.user)

        total= sum(item.subtotal for item in items)

        return render(request, 'cart.html',{'items':items,'total':total})
    else:
        return redirect('login_food')

@login_required
def add_cart(request,food_id):
    food=get_object_or_404(Food,id=food_id)

    cart_item, created=Cart.objects.get_or_create(user=request.user,food=food)

    if not created:
        cart_item.quantity +=1
        cart_item.save()
    return redirect('cart')
    

def register(request):
    form= RegisterForm(request.POST or None)  #create a form. if user submitted data, fill tit with that data

    if form.is_valid():
        user=form.save() # create a new user in the database and give me that user back
        login(request, user) # start a session for this user ( log them immediately)
        return redirect("login_food")
    
    return render(request, 'register.html',{'form':form})

def login_food(request):
    form=AuthenticationForm(request, data=request.POST or None)

    if form.is_valid():
        login(request, form.get_user())
        return redirect('food_list')
    
    return render (request, 'login_food.html', {'form':form})


@login_required
def user_logout(request):
    logout(request)
    return redirect('user_login') #redirect function name  # render html page 


@login_required
def placeorder(request):
    cart_items= Cart.objects.filter(user=request.user)
    total=sum(item.subtotal for item in cart_items)

    orders= Order.objects.create(user=request.user, total_amount=total)

    for item in cart_items:
        OrderItem.objects.create(
        order=orders,
        food=item.food,
        quantity=item.quantity,
        price=item.food.price
        )
    cart_items.delete()
    return redirect('order_history')
@login_required
def order_history(request):
    orders=Order.objects.filter(user=request.user).order_by('-created_at')
    return render(request,'order_history.html', {'orders':orders})
    
@login_required
def order_details(request, order_id):
    order=get_object_or_404(Order, id=order_id, user=request.user)

    items= OrderItem.objects.filter(order=order)

    return render(request,'order_details.html',{'order':order,'items':items})

