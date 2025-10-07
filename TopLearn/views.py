from django.shortcuts import render


def error404(request):
    context = {

    }
    return render(request, 'partial/404.html', context)
