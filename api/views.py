from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse
import json
from .models import User


def health(request):
    return JsonResponse({"message": "Health Check Complete."})


@csrf_exempt
def sum(request):
    body = json.loads(request.body.decode("utf-8"))
    name = body.get("name")
    a = body.get("a")
    b = body.get("b")

    return JsonResponse({"message": f"Requested sum by {name}, is {int(a)+int(b)}."})


@csrf_exempt
def add_user(request):
    body = json.loads(request.body.decode("utf-8"))
    name = body.get("name")
    salary = body.get("salary")

    user = User.objects.create(name=name, salary=salary)

    return JsonResponse(
        {
            "message": "user added successfully.",
            "user": {"id": user.id, "name": user.name, "salary": user.salary},
        }
    )


@csrf_exempt
def fetch_users(request):
    users = User.objects.all()
    serialized = [{"id": user.id,"name": user.name,"salary": user.salary} for user in users]

    return JsonResponse({"users": serialized})


def fetch_user(request, id):
    # user = list(User.objects.filter(id= id).values_list())

    # filter returns a list of set while get returns only one record
    # user = User.objects.filter(id=id)[0]

    user = User.objects.get(id=id)
    return JsonResponse({"name": user.name, "salary": user.salary})

def upate_user(request,user_id):
    user = User.objects.get(id=user_id)

    body = json.loads(request.body.decode("utf-8"))
    name = body.get("name")
    salary = body.get("salary")

    if name:
        user.name = name
    if salary:
        user.salary = salary

    user.save()

    return JsonResponse({"message":"user updated.","id":user.id,"name":user.name,"salary":user.salary})

def delete_user(request,user_id):
    user = User.objects.get(id=user_id).delete()
    return JsonResponse({"message":f"user with id {user_id} is deleted."})
    

