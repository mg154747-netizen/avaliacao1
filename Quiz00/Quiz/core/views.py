from django.shortcuts import render

def inicial(request):
    return render(request, 'index.html')

def gabarito(request):
    gabarito = {'q1': 'opc2', 'q2': 'opc1', 'q3': 'opc3'}
    context = {}

    if request.method == 'POST':
        # 1. Captura o nome inserido no HTML
        nome_usuario = request.POST.get('nome_aluno')
        
        score = 0
        respostas_usuario = {}
        
        for q_id in gabarito.keys():
            escolha = request.POST.get(q_id)
            respostas_usuario[q_id] = escolha
            if escolha == gabarito[q_id]:
                score += 1
        
        # 2. Adicione TUDO ao contexto para o template enxergar
        context = {
            'nome': nome_usuario,
            'score': score,
            'respostas': respostas_usuario,
            'gabarito': gabarito,
        }
        
    return render(request, 'gabarito.html', context)

    