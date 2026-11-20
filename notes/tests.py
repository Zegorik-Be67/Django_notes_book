from rest_framework.test import APITestCase
from rest_framework import status
from django.contrib.auth.models import User
from django.urls import reverse
from notes.models import Notes


class NotesPermissionTests(APITestCase):
    def setUp(self):
        self.user1 = User.objects.create_user(username='user1', password='password123')
        self.user2 = User.objects.create_user(username='user2', password='password123')

        self.note = Notes.objects.create(user=self.user1, note='test note', is_private=True)

        self.client.force_authenticate(user=self.user2)

    def test_user_cannot_delete_note(self):
        url = reverse('notes_api:note-detail', kwargs={'pk': self.note.pk})
        response = self.client.delete(url)
        print(response.status_code)
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    def test_user_cannot_get_other_user_private_note(self):
        url = reverse('notes_api:home-notes-list')
        data = {
            'note': 'hack note',
            'user': self.user1.pk,
            'is_private': True
        }
        response = self.client.post(url, data=data, format='json')
        print(response.status_code)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        created_note = Notes.objects.get(note='hack note')
        self.assertEqual(created_note.user, self.user2)

    def test_user_cannot_post_like_private_other_note(self):
        url = reverse('notes_api:like-notes-list', kwargs={'pk': self.note.pk})
        response = self.client.post(url)
        print(response.status_code)
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

