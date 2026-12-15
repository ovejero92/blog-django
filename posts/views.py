from django.shortcuts import render, redirect
from datetime import date
from django.http import Http404
from .models import Post
from posts.forms import FormPost
# from django.http import HttpResponse

POSTS = [
    {"id":1,"titulo":"Mi primer post", "autor":"Gus","fecha":date(2026,11,26),"publicado":True,"contenido":"rutas,vistas y templates"},
    {"id":2,"titulo":"Aprerendiendo Django", "autor":"Benja","fecha":date(2026,10,20),"publicado":False,"contenido":"rutas,vistas y templates"},
    {"id":3,"titulo":"Mi primer post", "autor":"Gus","fecha":date(2026,11,26),"publicado":True,"contenido":"rutas,vistas y templates"},
    {"id":4,"titulo":"Mi primer post", "autor":"Gus","fecha":date(2026,11,26),"publicado":True,"contenido":"rutas,vistas y templates"},
    {"id":5,"titulo":"Mi segundo post", "autor":"PEPE","fecha":date(2026,12,1),"publicado":True,"contenido":"rutas,vistas y templates"},
    
]

def inicio(request):

    return render(request, "posts/inicio.html")

def listar_posts(request):
    posts = Post.objects.filter(estado=Post.Estado.PUBLICADO)
    return render(request, "posts/lista_posts.html", {"posts": posts})

def detalle_post(request, post_id):

    print("request method:", request.method )

    for post in POSTS:
        if post["id"] == post_id:
            return render(request, "posts/detalle_post.html", {"post": post})
    raise Http404("El post no exite")

def contacto(request):
    return render(request, "posts/contacto.html")

def acerca_de(request):
    autor = {
        "nombre":"Gus",
        "bio":"Desarrollador python ",
        "especialidad":"Django"
    }
    return render(request,"posts/acerca_de.html",{"autor":autor})


def crear_post(request):

    print("Metodo: ", request.method)

    if request.method == "POST":

        print("datos", request.POST)

        contenido = request.POST.get("contenido")
        titulo = request.POST.get("titulo")
        estado = request.POST.get("estado")

        Post.objects.create(
            titulo=titulo,
            contenido=contenido,
            estado=estado
        )

        return redirect("inicio")

    form = FormPost()
    return render(request,"posts/crear_post.html", {"form": form})



