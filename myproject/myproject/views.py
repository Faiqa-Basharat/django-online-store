from django.shortcuts import render

def home(request):
    return render(request, "website/index.html")

def product(request):
    return render(request, "website/product.html")

def cart(request):
    return render(request, "website/cart.html")

def checkout(request):
    return render(request, "website/checkout.html")