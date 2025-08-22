from django.db import models
from django.contrib.auth.models import AbstractUser

# Create your models here.

class Customuser (AbstractUser):
    cpf = models.CharField(max_length=11, unique=True, blank=False, null=False)
    status_voto = models.BooleanField(default=False)

    def __str__(self):
        return self.username

    @classmethod
    def salvar(cls, username, password, email, cpf):
        return cls.objects.create_user(username= username, password=password, email=email, cpf=cpf)
    
class Logomarca(models.Model):
    descricao = models.CharField(max_length=100)
    imagem = models.ImageField(upload_to='logomarcas/')
    votos = models.IntegerField(default=0)

    def __str__(self):
        return self.descricao
    
    @classmethod
    def salvar(cls, descricao, imagem):
        return cls.objects.create(descricao=descricao, imagem=imagem)
    
    @classmethod
    def editar(cls, id, descricao, imagem):
        logomarca = cls.objects.get(id=id)
        logomarca.descricao = descricao
        if imagem:
            logomarca.imagem = imagem
        logomarca.save()
        return logomarca
    
    @classmethod
    def listar(cls):
        return cls.objects.all()
    
    @classmethod
    def votar(cls, id):
        logomarca = cls.objects.get(id=id)  # aqui é get e não filter
        logomarca.votos += 1
        logomarca.save()
        return logomarca