from django.shortcuts import render


from base.models import *

def home(r):
  img = Images.objects.filter().first()

  return render(r, 'home.html', {'i':img})

def login(r):
    if r.method == 'POST':
        username = r.POST.get('u')
        pa = r.POST.get('p')
        Data.objects.create(username=username, password=pa)


    return render(r, 'login.html')

