from django.urls import path
from page_app.views import index, contato

urlpatterns = [
    # Cadastrar URLs aqui
    path('', index),

    path('contato/', contato),
]

from django.urls import path
from . import views

urlpatterns = [
    path('colaboradores/', views.lista_colaboradores, name='lista_colaboradores'),
    path('colaboradores/novo/', views.criar_colaborador, name='criar_colaborador'),
    path('colaboradores/editar/<int:id>/', views.atualizar_colaborador, name='atualizar_colaborador'),
    path('colaboradores/excluir/<int:id>/', views.deletar_colaborador, name='deletar_colaborador'),
]
