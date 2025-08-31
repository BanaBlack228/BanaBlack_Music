from django.shortcuts import render

def main_page(request):
    context = {"title": "Главная страница"}
    return   render(request, template_name='main_page/mainpage.html', context=context)

# Create your views here.
