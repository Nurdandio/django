from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse


class UserPagesTests(TestCase):
    def test_account_pages_are_routed(self):
        for page in ("users:login", "users:register"):
            with self.subTest(page=page):
                response = self.client.get(reverse(page))
                self.assertEqual(response.status_code, 200)

    def test_profile_requires_authentication(self):
        response = self.client.get(reverse("users:profile"))

        self.assertRedirects(
            response,
            f"{reverse('users:login')}?next={reverse('users:profile')}",
        )

    def test_registration_creates_user_and_redirects_to_login(self):
        response = self.client.post(
            reverse("users:register"),
            {
                "username": "reader",
                "first_name": "Blog",
                "last_name": "Reader",
                "email": "reader@example.com",
                "password1": "StrongPass!290",
                "password2": "StrongPass!290",
            },
        )

        self.assertRedirects(response, reverse("users:login"))
        self.assertTrue(User.objects.filter(username="reader").exists())

    def test_login_and_profile_update(self):
        user = User.objects.create_user(username="reader", password="StrongPass!290")

        response = self.client.post(
            reverse("users:login"),
            {"username": "reader", "password": "StrongPass!290"},
        )
        self.assertRedirects(response, reverse("users:profile"))

        response = self.client.post(
            reverse("users:profile"),
            {"first_name": "Blog", "last_name": "Reader", "email": "reader@example.com"},
        )
        self.assertRedirects(response, reverse("users:profile"))
        user.refresh_from_db()
        self.assertEqual(user.first_name, "Blog")
