
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST
from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Q
from django.core.mail import send_mail
from django.contrib.auth.models import User
from django.contrib.auth.hashers import make_password, check_password
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError
from django.utils import timezone
from django.conf import settings

from datetime import timedelta
import secrets

from .models import Item, Profile, PasswordResetOTP
from .forms import RegisterForm, ItemForm, ProfileForm


# HOME PAGE
def home(request):

    items = Item.objects.filter(status='ACTIVE')

    sort_by = request.GET.get('sort', 'newest')

    if sort_by == 'oldest':
        items = items.order_by('date')
    else:
        sort_by = 'newest'
        items = items.order_by('-date')

    search_query = request.GET.get('q', '').strip()

    if search_query:
        items = items.filter(
            Q(title__icontains=search_query) |
            Q(location__icontains=search_query) |
            Q(description__icontains=search_query)
        )

    item_type = request.GET.get('type', '')

    if item_type in ['LOST', 'FOUND']:
        items = items.filter(item_type=item_type)

    category = request.GET.get('category', '')

    valid_categories = [
        choice[0] for choice in Item.CATEGORY_CHOICES
    ]

    if category in valid_categories:
        items = items.filter(category=category)

    paginator = Paginator(items, 6)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'items': page_obj.object_list,
        'page_obj': page_obj,
        'lost_count': Item.objects.filter(
            item_type='LOST',
            status='ACTIVE'
        ).count(),
        'found_count': Item.objects.filter(
            item_type='FOUND',
            status='ACTIVE'
        ).count(),
        'search_query': search_query,
        'selected_type': item_type,
        'selected_category': category,
        'sort_by': sort_by,
        'categories': Item.CATEGORY_CHOICES,
    }

    return render(request, 'home.html', context)


# ITEM DETAIL PAGE
def item_detail(request, pk):

    item = get_object_or_404(
        Item,
        pk=pk,
        status='ACTIVE'
    )

    return render(
        request,
        'item_detail.html',
        {'item': item}
    )


# USER REGISTRATION
def register_view(request):

    if request.user.is_authenticated:
        return redirect('home')

    if request.method == 'POST':

        form = RegisterForm(request.POST)

        if form.is_valid():

            user = form.save()
            login(request, user)

            messages.success(
                request,
                'Your account was created successfully!'
            )

            return redirect('home')

    else:
        form = RegisterForm()

    return render(
        request,
        'register.html',
        {'form': form}
    )


# USER LOGIN
def login_view(request):

    if request.user.is_authenticated:
        return redirect('home')

    if request.method == 'POST':

        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            login(request, user)
            return redirect('home')

        messages.error(
            request,
            'Invalid username or password.'
        )

    return render(request, 'login.html')


# USER LOGOUT
@login_required
@require_POST
def logout_view(request):

    logout(request)

    messages.success(
        request,
        'You have logged out successfully.'
    )

    return redirect('home')


# REPORT A LOST OR FOUND ITEM
@login_required
def report_item(request):

    if request.method == 'POST':

        form = ItemForm(request.POST, request.FILES)

        if form.is_valid():

            item = form.save(commit=False)
            item.user = request.user
            item.save()

            messages.success(
                request,
                'Your item report was submitted successfully!'
            )

            return redirect('home')

    else:

        form = ItemForm(
            initial={'contact_email': request.user.email}
        )

    return render(
        request,
        'report_item.html',
        {'form': form}
    )


# MY REPORTS PAGE
@login_required
def my_reports(request):

    items = Item.objects.filter(
        user=request.user
    ).order_by('-created_at')

    return render(
        request,
        'my_reports.html',
        {'items': items}
    )


# MARK ITEM AS RETURNED
@login_required
@require_POST
def mark_as_returned(request, pk):

    item = get_object_or_404(
        Item,
        pk=pk,
        user=request.user
    )

    item.status = 'RETURNED'
    item.save(update_fields=['status'])

    messages.success(
        request,
        'Item successfully marked as returned!'
    )

    return redirect('my_reports')


# DELETE A REPORT
@login_required
@require_POST
def delete_report(request, pk):

    item = get_object_or_404(
        Item,
        pk=pk,
        user=request.user
    )

    item.delete()

    messages.success(
        request,
        'Report successfully deleted!'
    )

    return redirect('my_reports')


# EDIT A REPORT
@login_required
def edit_report(request, pk):

    item = get_object_or_404(
        Item,
        pk=pk,
        user=request.user
    )

    if request.method == 'POST':

        form = ItemForm(
            request.POST,
            request.FILES,
            instance=item
        )

        if form.is_valid():

            form.save()

            messages.success(
                request,
                'Report successfully updated!'
            )

            return redirect('my_reports')

    else:

        form = ItemForm(instance=item)

    return render(
        request,
        'edit_report.html',
        {'form': form, 'item': item}
    )


# USER PROFILE
@login_required
def profile_view(request):

    profile, created = Profile.objects.get_or_create(
        user=request.user
    )

    if request.method == 'POST':

        form = ProfileForm(
            request.POST,
            request.FILES,
            instance=profile
        )

        if form.is_valid():

            form.save()

            messages.success(
                request,
                'Your profile has been updated successfully!'
            )

            return redirect('profile')

    else:
        form = ProfileForm(instance=profile)

    return render(
        request,
        'profile.html',
        {'form': form}
    )


# ==========================================
# PASSWORD RESET USING EMAIL OTP
# ==========================================

# STEP 1: SEND OTP TO EMAIL
def password_reset_request(request):

    if request.method == 'POST':

        email = request.POST.get('email', '').strip()

        user = User.objects.filter(
            email__iexact=email,
            is_active=True
        ).first()

        if user:

            otp = str(secrets.randbelow(900000) + 100000)

            PasswordResetOTP.objects.update_or_create(
                user=user,
                defaults={
                    'otp_hash': make_password(otp),
                    'expires_at': timezone.now() + timedelta(minutes=5)
                }
            )

            try:

                send_mail(
                    subject='ReBelong - Password Reset OTP',
                    message=(
                        f'Hello {user.username},\n\n'
                        f'Your ReBelong password reset OTP is: {otp}\n\n'
                        'This OTP is valid for 5 minutes.\n\n'
                        'If you did not request this, please ignore this email.\n\n'
                        'ReBelong Team'
                    ),
                    from_email=settings.DEFAULT_FROM_EMAIL,
                    recipient_list=[user.email],
                    fail_silently=False,
                )

                request.session['password_reset_user_id'] = user.id
                request.session.pop('password_reset_verified', None)

            except Exception:

                PasswordResetOTP.objects.filter(user=user).delete()

                messages.error(
                    request,
                    'Unable to send OTP. Please try again later.'
                )

                return render(
                    request,
                    'password_reset.html'
                )

        # Same response whether email exists or not
        messages.success(
            request,
            'If an account exists with that email, an OTP will be sent.'
        )

        if user:
            return redirect('verify_otp')

    return render(
        request,
        'password_reset.html'
    )


# STEP 2: VERIFY OTP
def verify_otp(request):

    user_id = request.session.get('password_reset_user_id')

    if not user_id:
        return redirect('password_reset')

    user = get_object_or_404(User, id=user_id)

    otp_record = PasswordResetOTP.objects.filter(
        user=user
    ).first()

    if not otp_record:
        messages.error(request, 'OTP not found. Request a new OTP.')
        return redirect('password_reset')

    if request.method == 'POST':

        entered_otp = request.POST.get('otp', '').strip()

        if not otp_record.expires_at or timezone.now() > otp_record.expires_at:

            otp_record.delete()

            request.session.pop('password_reset_user_id', None)

            messages.error(
                request,
                'OTP expired. Please request a new OTP.'
            )

            return redirect('password_reset')

        if check_password(entered_otp, otp_record.otp_hash):

            request.session['password_reset_verified'] = True

            return redirect('reset_new_password')

        messages.error(
            request,
            'Invalid OTP. Please try again.'
        )

    return render(
        request,
        'verify_otp.html'
    )


# STEP 3: SET NEW PASSWORD
def reset_new_password(request):

    user_id = request.session.get('password_reset_user_id')

    verified = request.session.get('password_reset_verified')

    if not user_id or not verified:
        return redirect('password_reset')

    user = get_object_or_404(User, id=user_id)

    if request.method == 'POST':

        password1 = request.POST.get('password1', '')
        password2 = request.POST.get('password2', '')

        if password1 != password2:

            messages.error(
                request,
                'Passwords do not match.'
            )

        else:

            try:

                validate_password(password1, user)

                user.set_password(password1)
                user.save()

                PasswordResetOTP.objects.filter(
                    user=user
                ).delete()

                request.session.pop('password_reset_user_id', None)
                request.session.pop('password_reset_verified', None)

                messages.success(
                    request,
                    'Password changed successfully. Please login.'
                )

                return redirect('login')

            except ValidationError as error:

                for message in error.messages:
                    messages.error(request, message)

    return render(
        request,
        'reset_new_password.html'
    )
