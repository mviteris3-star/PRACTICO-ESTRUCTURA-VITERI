from django.shortcuts import render
def presentar(request):
    resultado = {}

    if request.method == 'POST':
        datos = request.POST['analizar']

        try:
            lista = list(map(int, datos.split(',')))

            resultado['suma'] = sum(lista)
            resultado['promedio'] = sum(lista)/len(lista)
            resultado['mayor'] = max(lista)
            resultado['menor'] = min(lista)

            resultado['pares'] = list(filter(lambda x: x % 2 == 0, lista))
            resultado['impares'] = list(filter(lambda x: x % 2 != 0, lista))
            resultado['cuadrados'] = list(map(lambda x: x ** 2, lista))
            resultado['ordenados'] = sorted(lista)

        except ValueError:
            resultado['error'] = "Solo se permiten números enteros separados por comas."

    return render(request, 'base.html', resultado)