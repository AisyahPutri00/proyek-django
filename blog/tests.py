from django.contrib.auth import get_user_model
from django.test import TestCase

from .models import Post


class PostTests(TestCase):
    def setUp(self):
        self.author = get_user_model().objects.create_user(username="author")
        self.post = Post.objects.create(
            author=self.author,
            title="Test post",
            text="Post content",
        )

    def test_string_representation_is_title(self):
        self.assertEqual(str(self.post), "Test post")

    def test_publish_sets_and_saves_published_date(self):
        self.assertIsNone(self.post.published_date)

        self.post.publish()

        self.post.refresh_from_db()
        self.assertIsNotNone(self.post.published_date)
