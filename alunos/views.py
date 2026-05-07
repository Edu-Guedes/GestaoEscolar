from django.shortcuts import render

# Create your views here.
#  (lista_view, novo_view, detalhe_view). Cada uma deve usar o atalho render() para exibir seu respectivo template (ex: alunos/lista.html). Nenhuma lógica complexa é necessária.

def  lista_view(request):
    return render(request, 'alunos/lista.html')

def  novo_view(request):
    return render(request, 'alunos/novo.html')

def  detalhe_view(request):
    return render(request, 'alunos/detalhe.html')