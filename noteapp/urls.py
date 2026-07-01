from django.urls import path
from . import views
urlpatterns = [
    path('',views.home,name='home'),
    path('add_note/',views.add_note,name='add_note'),
    path('delete_note/<int:id>/',views.delete_note,name='delete_note'),
    path('edit_note/<int:id>/',views.edit_note,name='edit_note')
]
