from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Product
from .serlializers import ProductSerializer
import json


@api_view(["GET"])
def health_check(request):
    response = {"message": "health-check done."}
    return Response(response)


@api_view(["GET"])
def sum(request, a, b):
    return Response({"sum": f"{a+b}"})

@api_view(["POST"])
def sum_post(request):
    body = json.loads(request.body.decode("utf-8"))
    a = body.get("a")
    b = body.get("b")
    return Response({"sum": f"{a+b}"})

#----------- QuerySet Opertions -----------------#

@api_view(["POST"])
def add_product(request):
    product = ProductSerializer(data=request.data)
    if product.is_valid():
        product.save()
    return Response(product.data)

@api_view(["GET"])
def fetch_products(request):
    products = Product.objects.all()
    serialized = ProductSerializer(products,many=True)
    return Response({"message":"well done","products": serialized.data})

@api_view(["GET"])
def fetch_prouct(request,pid):
    product = Product.objects.get(id=pid)
    sp = ProductSerializer(product)
    return Response({"message":"well done","products": sp.data})

@api_view(["POST"])
def upate_product(request,pid):
    product = Product.objects.get(id=pid)
    sp = ProductSerializer(instance=product,data=request.data, partial=True)

    if sp.is_valid():
        sp.save()
    return Response(sp.data) 

@api_view(["GET"])
def delete_product(request,pid):
    product = Product.objects.get(id=pid).delete()
    return Response({"message":f"Product {pid} is deleted."})
      
