from django.shortcuts import render,redirect
from blog_app.models import *
from blog_app.forms import *
from django.contrib.auth import login,logout
from django.contrib.auth.decorators import login_required


def profilepage(request):
    return render(request,'profilepage.html')

@login_required
def profileEdit(request):
    if request.method=='POST':
        data=ProfileUpdateForm(request.POST, request.FILES, instance=request.user)
        if data.is_valid():
            data.save()
            return redirect('profilepage')
    data=ProfileUpdateForm(instance=request.user)
    context={
        'data':data,
        'profile':'Edit Profile',
    }
    return render(request,'infoForms.html',context)


def Registrationpage(request):
    if request.method=='POST':
        regdata=RegistrationForm(request.POST, request.FILES)
        if regdata.is_valid():
            regdata.save()
            return redirect('loginpage')
    regdata=RegistrationForm()
    context={
        'regdata':regdata,
    }
    return render(request,'registerpage.html',context)


def loginpage(request):
    if request.method=='POST':
        logdata=LoginForm(request,request.POST)
        if logdata.is_valid():
            user=logdata.get_user()
            login(request,user)
            return redirect('profilepage')
        
    logdata=LoginForm()
    context={
        'logdata':logdata,
    }     
    return render(request,'loginpage.html',context)

@login_required
def Logoutpage(request):
    logout(request)
    return redirect('blogPage')

@login_required
def categoryViewpage(request):
    catdata=CategoryModel.objects.all()
    context={
        'catdata':catdata
    }
    return render(request,'categoryViewpage.html',context)

@login_required
def categorypage(request):
    if request.method=='POST':
        data=CategoryForm(request.POST)
        if data.is_valid():
            data.save()
            return redirect('categoryViewpage')
    data=CategoryForm()
    context={
        'data':data,
        'Catagory':'Add Catagory',
    }
    return render(request,'infoForms.html',context)

@login_required
def categoryEdit(request,id):
    catedit=CategoryModel.objects.get(id=id)
    if request.method=='POST':
        data=CategoryForm(request.POST,instance=catedit)
        if data.is_valid():
            data.save()
            return redirect('categoryViewpage')
    data=CategoryForm(instance=catedit)
    context={
        'data':data,
        'Catagory':'Edit Catagory',
    }
    return render(request,'infoForms.html',context)

@login_required
def categoryDelete(request,id):
    CategoryModel.objects.get(id=id).delete()
    return redirect('categoryViewpage')

def blogPage(request):
    posts=PostModel.objects.all().order_by('-published_date', '-id')
    all_comments=CommentModel.objects.all()
    context={
        'data': posts,
        'all_comments': all_comments,
    }
    return render(request,'blogPage.html',context)

@login_required
def PostAdd(request):
    if request.method=='POST':
        data=PostForm(request.POST, request.FILES)
        if data.is_valid():
            pdata=data.save(commit=False)
            pdata.author=request.user
            pdata.save()
            return redirect('blogPage')
    data=PostForm()
    context={
        'data':data,
        'post':'Add Post',
    }
    return render(request,'infoForms.html',context)

@login_required
def PostEdit(request,id):
    data=PostModel.objects.get(id=id)
    if request.method=='POST':
        data=PostForm(request.POST,request.FILES,instance=data)
        if data.is_valid():
            data.save()
            return redirect('blogPage')
    data=PostForm(instance=data)
    context={
        'data':data,
        'post':'Edit Post',
    }
    return render(request,'infoForms.html',context)

@login_required
def PostDelete(request,id):
    PostModel.objects.get(id=id).delete()
    return redirect('blogPage')

def postsingleview(request,id):
    post=PostModel.objects.get(id=id)
    comments=CommentModel.objects.filter(post=post)
    context={
        'data':post,
        'comments':comments,
    }
    return render(request,'postsingleview.html',context)



@login_required
def CommentAdd(request,id):
    post=PostModel.objects.get(id=id)
    if request.method=='POST':
        data=CommentForm(request.POST)
        if data.is_valid():
            pdata=data.save(commit=False)
            pdata.post=post
            pdata.author=request.user
            pdata.save()
            return redirect('blogPage')
    data=CommentForm()
    context={
        'data':data,
        'comment':'Add Comment',
    }
    return render(request,'infoForms.html',context)

@login_required
def CommentEdit(request, id):
    comment = CommentModel.objects.get(id=id)
    if request.method == 'POST':
        data = CommentForm(request.POST, instance=comment)
        if data.is_valid():
            data.save()
            return redirect('blogPage')
    
    data = CommentForm(instance=comment)
    context = {
        'data': data,
        'comment': 'Edit Comment',
    }
    return render(request, 'infoForms.html', context)

@login_required
def CommentDelete(request, id):
    CommentModel.objects.get(id=id).delete()
    return redirect('blogPage')
