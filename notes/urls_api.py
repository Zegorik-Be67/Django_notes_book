from django.urls import path
from . import api_views

app_name = 'notes_api'

urlpatterns = [
    path('forum/', api_views.PublicNotesList.as_view(), name='public-notes-list'),
    path('forum/<int:pk>/', api_views.NoteDetail.as_view(), name='public-note-detail'),
    path('forum/<int:pk>/like/', api_views.LikedNotesList.as_view(), name='like-notes-list'),
    path('forum/<int:note_pk>/comments/', api_views.CommentsList.as_view(), name='comments-list'),
    path('forum/<int:note_pk>/comments/<int:pk>/edit/', api_views.CommentDetail.as_view(), name='comments-detail'),
    path('home/', api_views.HomeNotesList.as_view(), name='home-notes-list'),
    path('home/<int:pk>/', api_views.NoteDetail.as_view(), name='note-detail'),
    path('home/favorites/', api_views.FavoriteNotesList.as_view(), name='favorites-list'),
    path('home/favorites/<int:pk>/delete', api_views.FavoriteNotesDetail.as_view(), name='favorites-detail'),
    path('home/tags/add/', api_views.TagsList.as_view(), name='tags-list'),
    path('home/tags/<int:pk>/delete', api_views.TagsDetail.as_view(), name='tag-detail'),
]
