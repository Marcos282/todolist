from django.shortcuts import redirect, render
from .models import Tarefa 

def lista_tarefas(request):
    tarefas = Tarefa.objects.all()
    context = {'tarefas': tarefas}
    return render(request, 'lista_tarefas.html', context) 

def adicionar_tarefa(request):
    if request.method == 'POST':
        titulo = request.POST.get('titulo')

        if titulo:
            Tarefa.objects.create(
                titulo=titulo,
                concluida=False
            )
            return redirect('lista_tarefas')

    return render(request, 'adicionar_tarefa.html')    
    
def concluir_tarefa(request, tarefa_id):
    tarefa = Tarefa.objects.get(id=tarefa_id)
    tarefa.concluida = True
    tarefa.save()
    return redirect('lista_tarefas')

def editar_tarefa(request, tarefa_id):
    tarefa = Tarefa.objects.get(id=tarefa_id)

    if request.method == 'POST':
        titulo = request.POST.get('titulo')

        if titulo:
            tarefa.titulo = titulo
            tarefa.save()
            return redirect('lista_tarefas')

    context = {'tarefa': tarefa}
    return render(request, 'editar_tarefa.html', context)

def excluir_tarefa(request, tarefa_id):
    tarefa = Tarefa.objects.get(id=tarefa_id)
    tarefa.delete()
    return redirect('lista_tarefas')