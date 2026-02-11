from django.http import HttpResponse
from django.shortcuts import render

def layout(req):
  return render(req,'layout.html')