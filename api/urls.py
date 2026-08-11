from django.urls import path
from rest_framework.routers import DefaultRouter
from .views import StudentViewSet
# from .views import StudentListView, StudentDetailView
# urlpatterns=[
#     path('students/', StudentListView.as_view(), name='student-list'),
#     path('students/<int:pk>', StudentDetailView.as_view(), name='student-detail')
# ]

router=DefaultRouter()
router.register('students', StudentViewSet, basename='student')

urlpatterns = router.urls
