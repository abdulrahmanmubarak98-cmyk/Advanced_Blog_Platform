from django import forms
from blog.models import Post, Tag


class PostForm(forms.ModelForm):
    tags = forms.CharField(
        max_length=255,
        required=False,
        help_text="Separate tags with commas (e.g. python, django, programming)",
    )

    class Meta:
        model = Post
        fields = (
            "category",
            "title",
            "content",
            "image",
            "status",
            "tags",
        )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        # Display existing tags as comma-separated text
        if self.instance.pk:
            self.initial["tags"] = " ,".join(
                tag.name for tag in self.instance.tags.all()
            )

    def clean_tags(self):
        tags = self.cleaned_data.get("tags", "")
        tag_list = [tag.strip().title() for tag in tags.split(",") if tag.strip()]
        return ", ".join(tag_list)

    def save(self, author=None, commit=True):
        # Create the Post instance without saving it.
        post = super().save(commit=False)

        # Assign the author
        if author:
            post.author = author

        # Save the Post
        if commit:
            post.save()

            # Process the custom tags
            tags = self.cleaned_data.get("tags", "")

            tag_objects = []

            for tag_name in tags.split(","):
                normalized_name = tag_name.strip().title()

                if normalized_name:

                    tag, created = Tag.objects.get_or_create(name=normalized_name)
                    tag_objects.append(tag)
            post.tags.set(tag_objects)
        return post
