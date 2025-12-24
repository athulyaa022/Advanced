
from django.contrib import admin
from django.urls import path
from advanced_app.views import home, newsletter_subscription

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home, name='home'),
    path('newsletter/', newsletter_subscription, name='newsletter_subscription'),
]
