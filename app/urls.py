"""
URL configuration for config project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.urls import path,include
from . import views

urlpatterns = [
    path('',views.homepage,name="homepage"),
    path('signup/',views.authView,name="authView"),
    path('ngodash/',views.ngodash,name="ngodash"),
    path('ngoregister/',views.ngo_register_view,name="ngo_register_view"),
    path('choicepage/',views.choicepage,name="choicepage"),
    path('donation/reject/<int:id>/',views.reject_donation,name="reject_donation"),
    path('donation/accept/<int:id>/',views.accept_donation,name="accept_donation"),
    path('donordash/',views.donordash,name="donordash"),
    path('donorregister/',views.donor_register,name="donor_register"),
    path('donate/',views.donate,name="donate"),
    path('volundash/',views.volunteerdash,name="volunteerdash"),
    path('volunregister/',views.volunteer_profile_register,name="volunteer_profile_register"),

]
 