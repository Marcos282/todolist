#core/urls.py
from django.urls import path, include
from . import views

urlpatterns = [
    path('', views.lista_tarefas, name='lista_tarefas'),
    path('adicionar/', views.adicionar_tarefa, name='adicionar_tarefa'),
    path('concluida/<int:tarefa_id>/', views.concluir_tarefa, name='concluir_tarefa'),
    path('editar/<int:tarefa_id>/', views.editar_tarefa, name='editar_tarefa'),
    #path('deletar/<int:tarefa_id>/', views.deletar_tarefa, name='deletar_tarefa')
    path('excluir/<int:tarefa_id>/', views.excluir_tarefa, name='excluir_tarefa'),
]