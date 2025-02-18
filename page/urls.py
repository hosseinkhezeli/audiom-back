from django.urls import path, include

urlpatterns = [
    path('v1/', include(('page.api.v1.urls', 'page'), namespace='v1')),
]