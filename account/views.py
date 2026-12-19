from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate
from account.forms import RegisterForm
from django.contrib.auth import logout

from django.contrib import messages
from account.forms import (
    RegisterForm,
    EmailAuthenticationForm,
    ProfileUpdateForm,
    UserUpdateForm,
)
from django.views import View
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.decorators import login_required
from django.db import IntegrityError, transaction


class RegisterView(View):

    def get(self, request):
        form = RegisterForm()

        return render(
            request,
            "accounts/register.html",
            {"form": form},
        )

    def post(self, request):
        form = RegisterForm(request.POST)

        if form.is_valid():

            try:
                # Save the User and Profile as one database operation.
                with transaction.atomic():
                    user = form.save()

            except IntegrityError:
                # Handle database-level conflicts gracefully.
                form.add_error(
                    None,
                    "Registration could not be completed. "
                    "This email or username may already be in use. "
                    "Please review your details and try again.",
                )

                return render(
                    request,
                    "accounts/register.html",
                    {"form": form},
                )

            # Authenticate the newly registered user.
            user = authenticate(
                username=user.email,
                password=form.cleaned_data["password1"],
            )

            if user is None:
                form.add_error(
                    None,
                    "Your account was created, but automatic login failed. "
                    "Please log in manually.",
                )

                return render(
                    request,
                    "accounts/register.html",
                    {"form": form},
                )

            login(request, user)

            messages.success(request, f"Welcome {user.first_name}!")

            return redirect("home")

        return render(
            request,
            "accounts/register.html",
            {"form": form},
        )


class LoginView(View):
    def get(self, request):
        form = EmailAuthenticationForm()
        return render(
            request,
            "accounts/login.html",
            {"form": form},
        )

    def post(self, request):
        form = EmailAuthenticationForm(request, request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, "Welcome back " + user.first_name + "!")
            return redirect("home")
        # If validation fails, render the same form again
        return render(
            request,
            "accounts/login.html",
            {"form": form},
        )


class LogoutView(LoginRequiredMixin, View):
    def get(self, request):

        # End the user's authenticated session
        logout(request)

        # Send the user back to the login page.
        return redirect("login")


@login_required
def profile_update(request):

    if request.method == "POST":
        profile_form = ProfileUpdateForm(
            request.POST, request.FILES, instance=request.user.profile
        )

        user_form = UserUpdateForm(request.POST, instance=request.user)
        if user_form.is_valid() and profile_form.is_valid():
            with transaction.atomic():
                user_form.save()
                profile_form.save()
            messages.success(request, "Profile updated successfully.")
            return redirect("profile_page")

    else:
        # GET request: populate forms with existing database information.
        user_form = UserUpdateForm(instance=request.user)
        profile_form = ProfileUpdateForm(instance=request.user.profile)
    return render(
        request,
        "accounts/profile.html",
        {
            "user_form": user_form,
            "profile_form": profile_form,
        },
    )
