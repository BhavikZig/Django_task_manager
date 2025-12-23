from django.shortcuts import redirect, render
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from .forms import SignUpForm, AddRecordForm, AddTaskForm, UserUpdateForm
from .models import Record, Task
from django.db.models import Q
from django.core.paginator import Paginator

# Create your views here.
def home(request):
    if request.method == 'POST':
        username = request.POST.get('user_name')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            messages.success(request, f'Welcome back, {username}!')
            # return redirect('home')
            return redirect('tasks_home')
        else:
            # messages.add_message(request, messages.ERROR, 'Invalid username or password.')
            messages.error(request, 'Invalid username or password.')
            # return redirect('home')
            return redirect('tasks_home')
        
    else:
        if (request.user.is_authenticated):
            records = Record.objects.filter(created_by=request.user)
            # records = Record.objects.all()

            if (request.user.is_superuser):
                records = Record.objects.all()

            search_query = request.GET.get('search')
            if search_query:
                # Filter posts where the title OR content contains the search term (case-insensitive)
                records = records.filter(
                    Q(first_name__icontains=search_query) | Q(last_name__icontains=search_query) | Q(email__icontains=search_query)
                )
            paginator = Paginator(records, 2)
            page_number = request.GET.get('page')
            page_obj = paginator.get_page(page_number)
            context = {
                'records': page_obj,
                # 'search_query': search_query
            }
            return render(request, 'home.html', context)
        else:
            return render(request, 'home.html')

# def user_login(request):
#     pass

def user_logout(request):
    logout(request)
    messages.success(request, 'You have been logged out.')
    # return redirect('home')
    return redirect('tasks_home')

def user_register(request):
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            form.save()
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password1')
            user = authenticate(username=username, password=password)
            login(request, user)
            messages.success(request, f'Account created for {username}!')
            return redirect('home')
    else:
        form = SignUpForm()
        return render(request, 'register.html', {'form': form})
    
    return render(request, 'register.html', {'form': form})

# def user_record(request, pk):
#     if request.user.is_authenticated:
#         record = Record.objects.get(id=pk)
#         return render(request, 'record.html', {'customer_record': record})
#     else:
#         messages.error(request, 'You must be logged in to view that page.')
#         return redirect('home')
    
# def delete_record(request, pk):
#     if request.user.is_authenticated:
#         record = Record.objects.get(id=pk)
#         record.delete()
#         messages.success(request, 'Record deleted successfully!')
#         return redirect('home')
#     else:
#         messages.error(request, 'You must be logged in to view that page.')
#         return redirect('home')
    
# def add_record(request):
#     form = AddRecordForm(request.POST or None)
#     if request.user.is_authenticated:
#         if request.method == "POST":
#             if form.is_valid():
#                 add_record = form.save()
#                 messages.success(request, "Record Added...")
#                 return redirect('home')
#         return render(request, 'add_record.html', {'form':form})
#     else:
#         messages.success(request, "You Must Be Logged In...")
#         return redirect('home')
    
# def update_record(request, pk):
#     if request.user.is_authenticated:
#         record = Record.objects.get(id=pk)
#         form = AddRecordForm(request.POST or None, instance=record)
#         if form.is_valid():
#             form.save()
#             messages.success(request, "Record Updated...")
#             return redirect('home')
#         return render(request, 'update_record.html', {'form':form})
#     else:
#         messages.success(request, "You Must Be Logged In...")
#         return redirect('home')


def tasks_home(request):
    if request.method == 'POST':
        username = request.POST.get('user_name')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            messages.success(request, f'Welcome back, {username}!')
            # return redirect('home')
            return redirect('tasks_home')
        else:
            # messages.add_message(request, messages.ERROR, 'Invalid username or password.')
            messages.error(request, 'Invalid username or password.')
            # return redirect('home')
            return redirect('tasks_home')
        
    else:
        if (request.user.is_authenticated):
            tasks = Task.objects.filter(created_by=request.user).order_by('due_date')

            if (request.user.is_superuser):
                tasks = Task.objects.all()

            search_query = request.GET.get('search')
            if search_query:
                # Filter posts where the title OR content contains the search term (case-insensitive)
                tasks = tasks.filter(
                    Q(title__icontains=search_query) | Q(description__icontains=search_query)
                )
            status_filter = request.GET.get('status')
            if status_filter:
                tasks = tasks.filter(status=status_filter)
            paginator = Paginator(tasks, 5)
            page_number = request.GET.get('page')
            page_obj = paginator.get_page(page_number)
            context = {
                'tasks': page_obj,
                # 'search_query': search_query
            }
            return render(request, 'home.html', context)
        else:
            return render(request, 'home.html')
        
def add_task(request):
    form = AddTaskForm(request.POST or None)
    if request.user.is_authenticated:
        if request.method == "POST":
            if form.is_valid():
                add_task = form.save(commit=False)
                add_task.created_by = request.user
                add_task.save()
                messages.success(request, "Task Added...")
                return redirect('tasks_home')
        return render(request, 'add_task.html', {'form':form})
    else:
        messages.success(request, "You Must Be Logged In...")
        return redirect('tasks_home')
    
def update_task(request, pk):
    if request.user.is_authenticated:
        task = Task.objects.get(id=pk)

        if request.method == 'POST':
            form = AddTaskForm(request.POST or None, instance=task)
            if form.is_valid():
                form.save()
                messages.success(request, "Task Updated...")
                return redirect('tasks_home')
        else:
            form = AddTaskForm(instance=task)
        return render(request, 'update_task.html', {'form':form, 'task':task})
    else:
        messages.success(request, "You Must Be Logged In...")
        return redirect('tasks_home')
    
def mark_as_done(request, id):
    if request.user.is_authenticated:
        task = Task.objects.get(id=id)
        task.status = "completed"
        task.save()
        return redirect('tasks_home')
    else:
        messages.success(request, "You Must Be Logged In...")
        return redirect('tasks_home')
    
def masrk_as_undone(request, id):
    if request.user.is_authenticated:
        task = Task.objects.get(id=id)
        task.status = "pending"
        task.save()
        return redirect('tasks_home')
    else:
        messages.success(request, "You Must Be Logged In...")
        return redirect('tasks_home')
    
def delete_task(request, id):
    if request.user.is_authenticated:
        task = Task.objects.get(id=id)
        task.delete()
        return redirect('tasks_home')
    else:
        messages.success(request, "You Must Be Logged In...")
        return redirect('tasks_home')

def profile(request):
    if request.user.is_authenticated:
        if request.method == 'POST':
            form = UserUpdateForm(request.POST, instance=request.user)
            if form.is_valid():
                form.save()
                messages.success(request, 'Profile updated successfully')
                return redirect('profile')
        else:
            form = UserUpdateForm(instance=request.user)
        return render(request, 'profile.html', {'form': form})
    else:
        messages.success(request, "You Must Be Logged In...")
        return redirect('tasks_home')
    

