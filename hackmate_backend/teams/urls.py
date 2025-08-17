from django.urls import path
from .views import AllParticipantsView, BestMatchesView

urlpatterns = [
    path('participants/', AllParticipantsView.as_view(), name='all-participants'),
    path('best-matches/', BestMatchesView.as_view(), name='best-matches'),
]
