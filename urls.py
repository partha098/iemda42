
from django.contrib import admin
from django.urls import path

import genaiapp.views

urlpatterns = [
    #path("admin/", admin.site.urls),

    path("",genaiapp.views.home),
    path("about-us/",genaiapp.views.about),
    path("insstd/",genaiapp.views.insstd),
    path("liststudents/",genaiapp.views.liststudents),
    path("delstd/",genaiapp.views.delstd),
    path("updsts/",genaiapp.views.updsts),
    path("activestudents/",genaiapp.views.activestudents)
    

    
    

]
