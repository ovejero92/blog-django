from django import forms


class FormPost(forms.Form):
    titulo = forms.CharField(max_length=100, label="titulo")
    contenido = forms.CharField(max_length=100, label="Contenido")