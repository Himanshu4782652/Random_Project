from django import forms
from .models import Comment

class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ['text']
        widgets = {
            'text': forms.Textarea(attrs={'rows': 3, 'placeholder': 'Add a comment...'}),
        }

    def __init__(self, *args, **kwargs):
        # We pass post and user to the form to check for duplicates
        self.post = kwargs.pop('post', None)
        self.user = kwargs.pop('user', None)
        super().__init__(*args, **kwargs)

    def clean(self):
        cleaned_data = super().clean()
        text = cleaned_data.get('text')

        if self.post and self.user and text:
            # CHECK: Duplicate Prevention Logic
            # Requirements: Prevent same author + text on same post
            exists = Comment.objects.filter(
                post=self.post,
                author=self.user,
                text=text
            ).exists()

            if exists:
                raise forms.ValidationError("You have already posted this exact comment on this post.")
        
        return cleaned_data