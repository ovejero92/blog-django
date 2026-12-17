from django.shortcuts import render, redirect, get_object_or_404
from datetime import date
from django.http import Http404
from .models import Post
from posts.forms import PostForm
# from django.http import HttpResponse

# POSTS = [
#     {"id":1,"titulo":"Mi primer post", "autor":"Gus","fecha":date(2026,11,26),"publicado":True,"contenido":"rutas,vistas y templates"},
#     {"id":2,"titulo":"Aprerendiendo Django", "autor":"Benja","fecha":date(2026,10,20),"publicado":False,"contenido":"rutas,vistas y templates"},
#     {"id":3,"titulo":"Mi primer post", "autor":"Gus","fecha":date(2026,11,26),"publicado":True,"contenido":"rutas,vistas y templates"},
#     {"id":4,"titulo":"Mi primer post", "autor":"Gus","fecha":date(2026,11,26),"publicado":True,"contenido":"rutas,vistas y templates"},
#     {"id":5,"titulo":"Mi segundo post", "autor":"PEPE","fecha":date(2026,12,1),"publicado":True,"contenido":"rutas,vistas y templates"},
    
# ]

def inicio(request):

    return render(request, "posts/inicio.html")

def listar_posts(request):
    # posts = Post.objects.filter(estado=Post.Estado.PUBLICADO)
    posts = Post.objects.all()
    return render(request, "posts/lista_posts.html", {"posts": posts})

def detalle_post(request, post_id):

    post = get_object_or_404(Post, id=post_id)
    return render(request,"posts/detalle_post.html",{"post":post})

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
        print("Usuario: ", request.user)
        
        if request.method == "POST":
             form = PostForm(request.POST , request.FILES)
             if form.is_valid():
                  post = form.save()
                  return redirect("detalle_post", post_id= post.id )
        else:
             form = PostForm(initial={"estado":Post.Estado.PUBLICADO})
        return render(
             request,
             "posts/post_form.html",
             { "form" : form , "accion": "Crear pulicacion"}
        )

def editar_post(request, post_id):
     post  = get_object_or_404(Post, id= post_id)
     if request.method == "POST":
          form = PostForm(request.POST, request.FILES , instance=post )
          if form.is_valid():
            form.save()
            return redirect("detalle_post", post_id=post.id)
     else:
        form = PostForm(instance=post)
     return render(
        request,
        "posts/post_form.html",
        {"form": form, "accion": "Editar publicación"},
     )

def eliminar_post(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    if request.method == "POST":
        post.delete()
        return redirect("lista_posts")
    return render(request, "posts/post_confirm_delete.html", {"post": post})
