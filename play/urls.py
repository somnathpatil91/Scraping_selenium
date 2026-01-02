from django.urls import path
from .import views
urlpatterns =[
    path('hello/',views.say_hello),
    path('hi/',views.hi_say),
    path('htmlreq/',views.htmlreq),
    path('form/',views.form),
    path('scraping/',views.scraping),

    path('',views.my_view)

]