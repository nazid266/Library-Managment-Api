from django.urls import path,include
from rest_framework.routers import DefaultRouter
from book.views import BookViewSet,AutherViewSet,CategoryViewSet,MemberViewSet,BorrowViewSet,ReturnViewSet

router=DefaultRouter()
router.register('books',BookViewSet)
router.register('authers',AutherViewSet)
router.register('categories',CategoryViewSet)
router.register('members',MemberViewSet)
router.register('borrows',BorrowViewSet,basename='borrows')
router.register('returns',ReturnViewSet,basename='returns')

urlpatterns = [
    path('',include(router.urls))
]
