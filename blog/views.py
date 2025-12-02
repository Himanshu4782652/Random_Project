from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Post
from .forms import CommentForm

def post_list(request):
    # Requirement: Display post list page
    posts = Post.objects.all().order_by('-created_at')
    
    # We will handle comment submission on the same page for simplicity,
    # or you can have a separate detail page. 
    # Here, let's assume a detail view for comments to keep the list clean,
    # OR we can pass a form to the list. 
    # Let's do a robust Post Detail view to handle comments properly.
    
    return render(request, 'blog/post_list.html', {'posts': posts})

@login_required
def post_detail(request, pk):
    post = get_object_or_404(Post, pk=pk)
    # Requirement: Show comments under each post
    comments = post.comments.all().order_by('-created_at')
    
    if request.method == 'POST':
        # Pass post and user to form for validation
        form = CommentForm(request.POST, post=post, user=request.user)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.post = post
            comment.author = request.user
            comment.save()
            return redirect('post_detail', pk=pk)
    else:
        form = CommentForm()

    return render(request, 'blog/post_detail.html', {
        'post': post,
        'comments': comments,
        'form': form
    })