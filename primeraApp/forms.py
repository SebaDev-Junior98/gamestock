from django import forms
from primeraApp.models import Plataforma,Videojuego,Movimientos,Calificacion,Categoria,Comentario
from django.contrib.auth.models import User,Group
from primeraApp.choices import TIPO_MOVIMIENTOS
from django.contrib.auth.forms import UserCreationForm
from datetime import date



class CategoriaForm(forms.ModelForm):
    class Meta:
        model = Categoria
        fields = '__all__'
        widgets = {
            'nombre_categoria': forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Ingrese el nombre de la categoría"
            })
        }

    def clean_nombre_categoria(self):
        nombre_categoria = self.cleaned_data.get("nombre_categoria")

        
        if nombre_categoria and not all(x.isalpha() or x.isspace() for x in nombre_categoria):
            raise forms.ValidationError("Solo se permiten letras y espacios.")
        
        return nombre_categoria

class PlataformaForm(forms.ModelForm):
    class Meta:
        model = Plataforma
        fields = '__all__'
        widgets = {
            'nombre_plataforma': forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Ingrese el nombre de la plataforma"
            })
        }
    def clean_nombre_plataforma (self):
        nombre_plataforma  = self.cleaned_data.get("nombre_plataforma")

        
        if nombre_plataforma and not all(x.isalpha() or x.isspace() for x in nombre_plataforma):
            raise forms.ValidationError("Solo se permiten letras y espacios.")
        
        return nombre_plataforma


class VideojuegoForm(forms.ModelForm):
    class Meta:
        model = Videojuego
        fields = '__all__'
        widgets = {
            'nombre_videojuego': forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Ingrese nombre del videojuego"
            }),
            'descripcion': forms.Textarea(attrs={
                "class": "form-control",
                "placeholder": "Ingrese descripción"
            }),
            'precio': forms.NumberInput(attrs={
                "class": "form-control"
            }),
            'stock': forms.NumberInput(attrs={
                "class": "form-control"
            }),
            'categoria': forms.Select(attrs={
                "class": "form-control"
            }),
            'plataforma': forms.Select(attrs={
                "class": "form-control"
            }),
        }
    def clean_nombre_videojuego(self):
        nombre_videojuego = self.cleaned_data.get("nombre_videojuego")

        
        if nombre_videojuego and not all(x.isalpha() or x.isspace() for x in nombre_videojuego):
            raise forms.ValidationError("Solo se permiten letras y espacios.")
        
        return nombre_videojuego
        

    def clean_descripcion(self):
        descripcion = self.cleaned_data.get("descripcion")

        
        if descripcion and not all(x.isalpha() or x.isspace() for x in descripcion):
            raise forms.ValidationError("Solo se permiten letras y espacios.")
        
        return descripcion
    
    def clean_stock(self):
        stock = self.cleaned_data.get('stock')

        if stock is None:
            raise forms.ValidationError("Debe ingresar el stock")

        if stock < 0:
            raise forms.ValidationError("El stock no puede ser negativo")

        if stock > 10000:
            raise forms.ValidationError("Stock demasiado alto (máx: 10000)")

        return stock   


class MovimientosForm(forms.ModelForm):
    class Meta:
        model = Movimientos
        fields = '__all__'
        widgets = {
            'videojuego': forms.Select(attrs={
                "class": "form-control"
            }),
            'cantidad': forms.NumberInput(attrs={
                "class": "form-control",
                "placeholder": "Ingrese la cantidad"
            }),
            'tipo': forms.Select(attrs={
                "class": "form-control"
            }),
            'fecha': forms.DateInput(attrs={
                "class": "form-control",
                "type": "date"
            }),
        }

    def clean_fecha(self):
        fecha = self.cleaned_data.get('fecha')

        if fecha:
            if fecha < date(2025, 1, 1) or fecha > date(2026, 12, 31):
                raise forms.ValidationError(
                    "La fecha debe estar entre el año 2025 y 2026"
                )

        return fecha
    
    def clean_cantidad(self):
        cantidad = self.cleaned_data.get('cantidad')

        if cantidad is None:
            raise forms.ValidationError("Debe ingresar una cantidad")

        if cantidad <= 0:
            raise forms.ValidationError("La cantidad debe ser mayor a 0")

        if cantidad > 1000:
            raise forms.ValidationError("Cantidad demasiado alta (máx: 1000)")

        return cantidad


class ComentarioForm(forms.ModelForm):
    class Meta:
        model = Comentario
        fields = ['texto']
        widgets = {
            'texto': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3
            })
        }



class CalificacionForm(forms.ModelForm):
    class Meta:
        model = Calificacion
        fields = ['puntuacion']
        widgets = {
            'puntuacion': forms.NumberInput(attrs={
                'class': 'form-control w-25 mx-auto',
                'min': 1,
                'max': 10
            })
        }





class CambiarPasswordForm(forms.Form):
    password1 = forms.CharField(
        label="Ingrese la contraseña nueva",
        widget=forms.PasswordInput(attrs={'placeholder': '*************'})
    )
    password2 = forms.CharField(
        label="Repita la contraseña nueva",
        widget=forms.PasswordInput(attrs={'placeholder': '*************'})
    )

    def clean(self):
        cleaned_data = super().clean()
        p1 = cleaned_data.get("password1")
        p2 = cleaned_data.get("password2")

        if p1 and p2 and p1 != p2:
            raise forms.ValidationError("Las contraseñas no coinciden")

        return cleaned_data



class RegistroForm(UserCreationForm):
    email = forms.EmailField(required=True)
    
    # campo para seleccionar grupo
    groups = forms.ModelChoiceField(
        queryset=Group.objects.all(),
        required=False,
        label="Rol / Grupo"
    )

    class Meta:
        model = User
        fields = ('username','first_name','last_name' ,'email', 'password1', 'password2', 'groups')

    def save(self, commit=True):
        user = super().save(commit=False)
        
        if commit:
            user.save()
            
            # asignar grupo
            if self.cleaned_data.get('groups'):
                user.groups.add(self.cleaned_data['groups'])

        return user