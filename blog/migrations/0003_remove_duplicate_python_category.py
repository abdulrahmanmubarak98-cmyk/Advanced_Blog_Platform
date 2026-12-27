from django.db import migrations


def remove_duplicate_python(apps, schema_editor):
    Category = apps.get_model("blog", "Category")
    db_alias = schema_editor.connection.alias

    Category.objects.using(db_alias).filter(
        name="Python",
        slug="python",
    ).delete()


class Migration(migrations.Migration):

    dependencies = [
        ("blog", "0002_populate_blog_categories"),
    ]

    operations = [
        migrations.RunPython(
            remove_duplicate_python,
            reverse_code=migrations.RunPython.noop,
        ),
    ]
