from django.test import TestCase
from django.urls import reverse
from .models import Note

class NoteModelTests(TestCase):
    def setUp(self):
        # Create a note to use for testing
        self.note = Note.objects.create(title='Test Note', content='This is a test note.')

    def test_note_creation(self):
        """Test that a note is created correctly."""
        self.assertEqual(self.note.title, 'Test Note')
        self.assertEqual(self.note.content, 'This is a test note.')

    def test_string_representation(self):
        """Test the string representation of a note."""
        self.assertEqual(str(self.note), 'Test Note')


class NoteViewTests(TestCase):
    def setUp(self):
        self.note = Note.objects.create(title='Test Note', content='This is a test note.')

    def test_note_list_view(self):
        """Test the note list view."""
        response = self.client.get(reverse('note_list'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'notes/note_list.html')
        self.assertContains(response, 'Test Note')

    def test_note_detail_view(self):
        """Test the note detail view."""
        response = self.client.get(reverse('note_detail', args=[self.note.pk]))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'notes/note_detail.html')
        self.assertContains(response, 'This is a test note.')

    def test_note_create_view(self):
        """Test the note create view."""
        response = self.client.post(reverse('note_create'), {
            'title': 'New Note',
            'content': 'Content for the new note.'
        })
        self.assertEqual(response.status_code, 302)  # Redirect after successful creation
        self.assertTrue(Note.objects.filter(title='New Note').exists())

    def test_note_update_view(self):
        """Test the note update view."""
        response = self.client.post(reverse('note_update', args=[self.note.pk]), {
            'title': 'Updated Title',
            'content': 'Updated content.'
        })
        self.note.refresh_from_db()  # Refresh the note object from the database
        self.assertEqual(response.status_code, 302)  # Redirect after successful update
        self.assertEqual(self.note.title, 'Updated Title')
        self.assertEqual(self.note.content, 'Updated content.')

    def test_note_delete_view(self):
        """Test the note delete view."""
        response = self.client.post(reverse('note_delete', args=[self.note.pk]))
        self.assertEqual(response.status_code, 302)  # Redirect after deletion
        self.assertFalse(Note.objects.filter(pk=self.note.pk).exists())
