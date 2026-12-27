from django.db import migrations


def ensure_categories(apps, schema_editor):
    Category = apps.get_model("blog", "Category")
    db_alias = schema_editor.connection.alias

    categories = [
        ("Technology", "Tech"),
        ("Django", "django"),
    ]

    for name, slug in categories:
        Category.objects.using(db_alias).get_or_create(
            name=name,
            defaults={"slug": slug},
        )


class Migration(migrations.Migration):

    dependencies = [
        ("blog", "0003_remove_duplicate_python_category"),
    ]

    operations = [
        migrations.RunPython(
            ensure_categories,
            reverse_code=migrations.RunPython.noop,
        ),
    ]
