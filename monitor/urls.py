from django.urls import path
from .views import ProcessDataView, process_monitor_view

urlpatterns = [
    path('api/processes/', ProcessDataView.as_view(), name='process-data'),
    path('', process_monitor_view, name='process-monitor'),
]