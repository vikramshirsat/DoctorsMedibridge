
from django.contrib import admin
from django.urls import path,include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',include('accounts.urls')),
    path('',include('doctor.urls')),
    path('',include('staffapp.urls')),
    path('',include('billing.urls'))
]
